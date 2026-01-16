
### MoveIt Demo in RViz

If you are unfamiliar with MoveIt, it is recommended to start with this to explore plenadg with MoveIt in RViz. This contains neither a real-world nor a simulated arm but just a model loaded within RViz for visualisation.

The robot description, moveit interface and RViz will all be loaded in the single demo launch file

```bash
ros2 launch enad_ar4_moveit_config demo.launch.py
```

---

### Control real-world arm with MoveIt in RViz

Start the `enad_ar4_driver` module, which will load configs and the robot description:

```bash
ros2 launch enad_ar4_driver driver.launch.py calibrate:=True
```

Start MoveIt and RViz:

```bash
ros2 launch enad_ar4_moveit_config moveit.launch.py
```

### Control simulated arm in Gazebo with MoveIt in RViz

Start the `enad_ar4_gazebo` module, which will start the Gazebo simulator and load the robot description.

```bash
ros2 launch enad_ar4_gazebo gazebo.launch.py
```

Start Moveit and RViz:

```bash
ros2 launch enad_ar4_moveit_config moveit.launch.py use_sim_time:=true include_gripper:=True
```

# for show the transformation matrix 

 ros2 run tf2_ros tf2_echo base_link gripper_base_link



# for test the algorithms

   <!-- In first terminal run -->
   ros2 launch enad_ar4_gazebo gazebo.launch.py
   <!-- In another one terminal run -->
   ros2 launch enad_ar4_moveit_config moveit.launch.py use_sim_time:=true include_gripper:=True
   <!-- In another one terminal run -->
   ros2 run enad_ar4_moveit_demos plan_around_objects
   <!-- And in another one terminal run -->
   ros2 run enad_ar4_moveit_demos hello_moveit

  

# for install all dependies 
rosdep install --from-paths src --ignore-src -y    

 ros2 topic info /tf --verbose

 ros2 topic echo /tf

# for controll by joints


   <!-- In first terminal run -->
ros2 launch enad_ar4_gazebo gazebo.launch.py
   <!-- In another one terminal run -->
ros2 run enad_ar4_control ar4_gazebo_input_node
   <!-- And in another one terminal run -->
 ros2 topic pub /joint_trajectory_controller/joint_trajectory trajectory_msgs/msg/JointTrajectory "
joint_names: [joint_1, joint_2, joint_3, joint_4, joint_5, joint_6]
points:
- positions: [0.0, -1.0, 1.0, 0.0, 1.57, 0.2]
  time_from_start: {sec: 3, nanosec: 0}
"


# 2. تشغيل IK Node
ros2 run enad_ar4_control ar4_ik_xyz_node

# 3. إرسال مسار لحام
ros2 topic pub /ar4/target_xyz geometry_msgs/msg/Point "
x: 0.55
y: 0.12
z: 0.28
" -r 1


source /opt/ros/jazzy/setup.bash
source ~/enad_robot_ws/install/setup.bash
alias build='cd ~/enad_robot_ws/ && colcon build && source ~/.bashrc'

alias Enad_1='source ~/.bashrc && ros2 launch enad_ar4_gazebo gazebo.launch.py '
alias Enad_2='source ~/.bashrc && ros2 launch enad_ar4_moveit_config moveit.launch.py use_sim_time:=true include_gripper:=True '
alias Enad_3='source ~/.bashrc && ros2 run enad_ar4_moveit_demos plan_around_objects '


alias Enad_controll_1='source ~/.bashrc &&  ros2 launch enad_ar4_gazebo gazebo.launch.py '
alias Enad_controll_2='source ~/.bashrc && ros2 run enad_ar4_control ar4_gazebo_input_node'
alias Enad_controll_3='source ~/.bashrc &&  ros2 topic pub /joint_trajectory_controller/joint_trajectory trajectory_msgs/msg/JointTrajectory "
joint_names: [joint_1, joint_2, joint_3, joint_4, joint_5, joint_6]
points:
- positions: [0.0, -1.0, 1.0, 0.0, 1.57, 0.2]
  time_from_start: {sec: 3, nanosec: 0}
" '


alias Matrix='source ~/.bashrc &&  ros2 run tf2_ros tf2_echo base_link gripper_base_link '
