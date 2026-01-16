cmake_minimum_required(VERSION 3.8)
project(enad_ar4_control)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# find dependencies
find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(trajectory_msgs REQUIRED)
find_package(geometry_msgs REQUIRED)
find_package(moveit_ros_planning_interface REQUIRED)

if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  # the following line skips the linter which checks for copyrights
  # comment the line when a copyright and license is added to all source files
  set(ament_cmake_copyright_FOUND TRUE)
  # the following line skips cpplint (only works in a git repo)
  # comment the line when this package is in a git repo and when
  # a copyright and license is added to all source files
  set(ament_cmake_cpplint_FOUND TRUE)
  ament_lint_auto_find_test_dependencies()
endif()

# First executable: ar4_gazebo_input_node
add_executable(ar4_gazebo_input_node src/ar4_gazebo_input_node.cpp)
ament_target_dependencies(
  ar4_gazebo_input_node
  rclcpp
  trajectory_msgs
  geometry_msgs
  moveit_ros_planning_interface
)

# Second executable: ar4_moveit_xyz_node  
add_executable(ar4_moveit_xyz_node src/ar4_moveit_xyz_node.cpp)
ament_target_dependencies(
  ar4_moveit_xyz_node
  rclcpp
  trajectory_msgs
  geometry_msgs
  moveit_ros_planning_interface
)

# Third executable: ar4_ik_xyz_node
add_executable(ar4_ik_xyz_node src/ar4_ik_xyz_node.cpp)
ament_target_dependencies(
  ar4_ik_xyz_node
  rclcpp
  geometry_msgs
  trajectory_msgs
)

install(TARGETS
  ar4_gazebo_input_node 
  ar4_moveit_xyz_node
  ar4_ik_xyz_node
  DESTINATION lib/${PROJECT_NAME}
)

ament_package()