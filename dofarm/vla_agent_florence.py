#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from std_msgs.msg import Float64
from cv_bridge import CvBridge
import cv2
import numpy as np
import time
import torch
from PIL import Image as PILImage
from transformers import AutoProcessor, AutoModelForCausalLM

class FlorenceVLAAgent(Node):
    def __init__(self):
        super().__init__('florence_vla_agent')

        self.get_logger().info("Loading Florence-2 Model... (This takes a minute)")
        model_id = 'microsoft/Florence-2-base'
        
        self.device = 'cuda' if torch.cuda.is_available() else 'cpu'
        
        self.model = AutoModelForCausalLM.from_pretrained(model_id, trust_remote_code=True).to(self.device).eval()
        self.processor = AutoProcessor.from_pretrained(model_id, trust_remote_code=True)
        
        self.get_logger().info(f"Model Loaded on {self.device}! Ready for instructions.")

        self.subscription = self.create_subscription(
            Image, '/camera/image_raw', self.image_callback, 10)
        self.bridge = CvBridge()
        
        self.pub_j1 = self.create_publisher(Float64, '/model/dof_arm/joint1/cmd_pos', 10)
        self.pub_j2 = self.create_publisher(Float64, '/model/dof_arm/joint2/cmd_pos', 10)

        self.target_text = "blue cube"  
        self.last_process_time = 0
        self.process_interval = 2.0 

    def image_callback(self, msg):
        if time.time() - self.last_process_time < self.process_interval:
            return
        self.last_process_time = time.time()

        try:
            cv_image = self.bridge.imgmsg_to_cv2(msg, "bgr8")
            pil_image = PILImage.fromarray(cv2.cvtColor(cv_image, cv2.COLOR_BGR2RGB))
            
            task = "<OPEN_VOCABULARY_DETECTION>"
            text = self.target_text
            
            inputs = self.processor(text=task, images=pil_image, return_tensors="pt").to(self.device)

            with torch.no_grad():
                generated_ids = self.model.generate(
                    input_ids=inputs["input_ids"],
                    pixel_values=inputs["pixel_values"],
                    max_new_tokens=1024,
                    do_sample=False,
                    num_beams=3
                )
                
            generated_text = self.processor.batch_decode(generated_ids, skip_special_tokens=False)[0]
            parsed_answer = self.processor.post_process_generation(
                generated_text, task=task, image_size=(pil_image.width, pil_image.height)
            )
            
            detection_data = parsed_answer.get(task, {})
            bboxes = detection_data.get('bboxes', [])
            
            if len(bboxes) > 0:
                box = bboxes[0]
                x1, y1, x2, y2 = box
                
                cx = (x1 + x2) / 2
                self.get_logger().info(f"Found '{self.target_text}' at X: {cx:.1f}")
                
                self.move_robot(cx, pil_image.width)
            else:
                self.get_logger().info(f"Looking for '{self.target_text}'...")

        except Exception as e:
            self.get_logger().error(f"Error: {e}")

    def move_robot(self, cx, width):
        center_x = width // 2
        error = (center_x - cx) / width 
        
        predicted_j1 = error * 2.5 
        predicted_j2 = 0.5 
        
        msg1 = Float64()
        msg1.data = float(predicted_j1)
        self.pub_j1.publish(msg1)
        
        msg2 = Float64()
        msg2.data = float(predicted_j2)
        self.pub_j2.publish(msg2)

def main(args=None):
    rclpy.init(args=args)
    node = FlorenceVLAAgent()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()