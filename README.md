# 🦾 2-DOF Robotic Arm with Camera Sensor

A ROS 2 simulation of a **2-degree-of-freedom robotic arm** equipped with a camera sensor, simulated in **Gazebo Ignition Fortress** and visualized in **RViz2**. The arm is capable of executing trajectory control (e.g., a square path) while the onboard camera streams a live visual feed.

---

## 📸 Previews

### Gazebo Ignition Fortress
<img width="1482" height="935" alt="Screenshot 2026-03-07 161056" src="https://github.com/user-attachments/assets/54d0e7e0-f142-45e7-b45b-594d8eae11a9" />


### RViz2 Visualization
<img width="755" height="496" alt="Screenshot 2026-03-07 161155" src="https://github.com/user-attachments/assets/8e034925-1c63-4ec3-a7bd-31b6c41eb922" />


### Camera Sensor Output
<img width="279" height="199" alt="Screenshot 2026-03-07 161220" src="https://github.com/user-attachments/assets/9e1c3b7a-9318-485b-81de-e51710e1451f" />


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

### Gazebo Ignition Fortress — Arm following a square trajectory



https://github.com/user-attachments/assets/1ec8a352-0a3d-48f3-9c34-c15c719a45b7



---

### RViz2 — Joint states and TF frames visualized in real-time



https://github.com/user-attachments/assets/a0237698-8029-4c31-889a-d0cc9b709c64



---

### Camera Feed — Live image stream from the mounted camera sensor



https://github.com/user-attachments/assets/af888075-84f1-41e1-be55-56b8b767e6c5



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
