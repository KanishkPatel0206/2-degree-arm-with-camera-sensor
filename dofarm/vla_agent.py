#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from std_msgs.msg import Float64
from cv_bridge import CvBridge
import cv2
import numpy as np
import time

class VLAAgent(Node):
    def __init__(self):
        super().__init__('vla_agent')

        self.subscription = self.create_subscription(
            Image, 
            '/camera/image_raw', 
            self.image_callback, 
            10)
        self.bridge = CvBridge()

        self.pub_j1 = self.create_publisher(Float64, '/model/dof_arm/joint1/cmd_pos', 10)
        self.pub_j2 = self.create_publisher(Float64, '/model/dof_arm/joint2/cmd_pos', 10)

        self.last_process_time = 0
        self.process_interval = 2.0 

        self.get_logger().info("VLA Agent Started. Waiting for video feed...")

    def image_callback(self, msg):
        current_time = time.time()
        if current_time - self.last_process_time < self.process_interval:
            return
        self.last_process_time = current_time

        try:
            cv_image = self.bridge.imgmsg_to_cv2(msg, "bgr8")
            
            target_joint_angles = self.mock_vla_inference(cv_image)

            if target_joint_angles:
                self.move_robot(target_joint_angles)

        except Exception as e:
            self.get_logger().error(f'Error processing image: {str(e)}')

    def mock_vla_inference(self, image):
        """
        This simulates a VLA model. 
        Instead of a neural net, we look for red pixels.
        If Red is on the LEFT -> Move Left.
        If Red is on the RIGHT -> Move Right.
        """
        hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
        
        lower_red = np.array([0, 120, 70])
        upper_red = np.array([10, 255, 255])
        mask = cv2.inRange(hsv, lower_red, upper_red)
        
        contours, _ = cv2.findContours(mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
        
        if contours:
            c = max(contours, key=cv2.contourArea)
            M = cv2.moments(c)
            if M["m00"] != 0:
                cx = int(M["m10"] / M["m00"]) 
                cy = int(M["m01"] / M["m00"])
                
                height, width, _ = image.shape
                center_x = width // 2
                
                self.get_logger().info(f"Red object seen at X: {cx}")

                error = (center_x - cx) / width 
                
                predicted_j1 = error * 2.0  
                predicted_j2 = 0.5 
                
                return (predicted_j1, predicted_j2)
        
        return None

    def move_robot(self, angles):
        q1, q2 = angles
        
        msg1 = Float64()
        msg1.data = float(q1)
        self.pub_j1.publish(msg1)
        
        msg2 = Float64()
        msg2.data = float(q2)
        self.pub_j2.publish(msg2)
        
        self.get_logger().info(f"Moving to: J1={q1:.2f}, J2={q2:.2f}")

def main(args=None):
    rclpy.init(args=args)
    node = VLAAgent()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()