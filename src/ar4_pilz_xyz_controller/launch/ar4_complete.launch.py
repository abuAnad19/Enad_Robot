from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import ExecuteProcess, TimerAction

def generate_launch_description():
    return LaunchDescription([
        # Main controller node
        Node(
            package="ar4_pilz_xyz_controller",
            executable="ar4_pilz_go_to_xyz",
            name="ar4_pilz_controller",
            output="screen",
            emulate_tty=True,
            parameters=[
                {"move_group": "ar4_arm"},
                {"reference_frame": "base_link"},
                {"velocity_scaling": 0.5},
            ]
        ),
        
        # Optional: Command line interface node
        ExecuteProcess(
            cmd=['echo', 'AR4 Controller Started. Use:'],
            output='screen'
        ),
        
        ExecuteProcess(
            cmd=['echo', '  ros2 topic pub /ar4/target_position geometry_msgs/msg/Point "{x: 0.3, y: 0.0, z: 0.2}"'],
            output='screen'
        ),
    ])
