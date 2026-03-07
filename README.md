# 🦾 2-DOF Robotic Arm with Camera Sensor

A ROS 2 simulation of a **2-degree-of-freedom robotic arm** equipped with a camera sensor, simulated in **Gazebo Ignition Fortress** and visualized in **RViz2**. The arm is capable of executing trajectory control (e.g., a square path) while the onboard camera streams a live visual feed.

---

## 📸 Previews

### Gazebo Ignition Fortress
https://private-user-images.githubusercontent.com/251115775/559689947-9c46f028-2f54-4c17-a6fd-90d99108591d.png

### RViz2 Visualization
![RViz2 View](https://private-user-images.githubusercontent.com/251115775/559689982-432ea84f-8693-423f-a8e0-0cec3b4bbc36.png)

### Camera Sensor Output
![Camera Output](https://private-user-images.githubusercontent.com/251115775/559689996-b5295bfe-4b06-4376-83b4-e1c690707cbe.png)

---

## ✨ Features

- **2-DOF Robotic Arm** — Two revolute joints providing rotational motion in simulation
- **Camera Sensor** — Onboard camera mounted on the arm, streaming image data via ROS 2 topics
- **Gazebo Ignition Fortress** — Full physics simulation with sensor plugin support
- **RViz2 Integration** — Real-time joint state and TF visualization
- **Trajectory Control** — Python node that commands the arm to follow a square trajectory
- **URDF Model** — Clean robot description with links, joints, and sensor definitions

---

## 📁 Repository Structure

```
2-degree-arm-with-camera-sensor/
├── dofarm/          # Main ROS 2 Python package (nodes, controllers)
├── launch/          # Launch files to start Gazebo + RViz2
├── resource/        # Package resource files
├── urdf/            # URDF/Xacro robot description files
├── package.xml      # ROS 2 package manifest
├── setup.cfg        # Python package setup config
└── setup.py         # Python package setup script
```

---

## 🛠️ Prerequisites

- **ROS 2** (Humble or compatible distribution)
- **Gazebo Ignition Fortress**
- **RViz2**
- **Python 3**
- Required ROS 2 packages:
  - `ros_gz_sim`
  - `ros_gz_bridge`
  - `robot_state_publisher`
  - `joint_state_publisher`

---

## 🚀 Installation & Setup

**1. Clone the repository into your ROS 2 workspace:**
```bash
cd ~/ros2_ws/src
git clone https://github.com/KanishkPatel0206/2-degree-arm-with-camera-sensor.git
```

**2. Install dependencies:**
```bash
cd ~/ros2_ws
rosdep install --from-paths src --ignore-src -r -y
```

**3. Build the workspace:**
```bash
colcon build
source install/setup.bash
```

---

## ▶️ Running the Simulation

**Launch Gazebo + RViz2:**
```bash
ros2 launch dofarm <launch_file_name>.launch.py
```

**Run the trajectory controller (square path):**
```bash
ros2 run dofarm <trajectory_node_name>
```

> Replace `<launch_file_name>` and `<trajectory_node_name>` with the actual filenames found in the `launch/` and `dofarm/` directories.

---

## 🎥 Demo Videos

| View | Description |
|------|-------------|
| **Gazebo Ignition Fortress**

https://github.com/user-attachments/assets/83b6f50d-aed4-4c79-ad54-c06d11512453

| Arm following a square trajectory in simulation |
| **RViz2** | Joint states and TF frames visualized in real-time |
| **Camera Feed** | Live image stream from the mounted camera sensor |

---

## 🤖 How It Works

1. The **URDF** defines the robot's two revolute joints and an attached camera sensor link.
2. A **ROS 2 Python node** publishes joint position commands to drive the arm along a predefined square trajectory.
3. **Gazebo Ignition Fortress** simulates the physics and renders the camera image, publishing it to a ROS 2 image topic.
4. **RViz2** subscribes to `/joint_states` and `/tf` to display the arm's pose in real time.
5. The camera output can be viewed via RViz2's image display or any compatible ROS 2 image viewer.

---

## 📄 License

This project is open source. See the repository for details.

---

## 🙋 Author

**Kanishk Patel** — [GitHub Profile](https://github.com/KanishkPatel0206)
