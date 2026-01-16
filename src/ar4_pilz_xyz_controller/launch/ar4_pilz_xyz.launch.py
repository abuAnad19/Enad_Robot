from launch import LaunchDescription
from launch_ros.actions import Node
from launch.substitutions import PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare

def generate_launch_description():
    return LaunchDescription([
        Node(
            package="ar4_pilz_xyz_controller",
            executable="ar4_pilz_go_to_xyz",  # REMOVED .py extension
            name="ar4_pilz_controller",
            output="screen",
            emulate_tty=True,
            parameters=[
                {"move_group": "ar4_arm"},
                {"planner_lin": "LIN"},
                {"planner_ptp": "PTP"},
                {"reference_frame": "base_link"},
                {"velocity_scaling": 0.5},
                {"acceleration_scaling": 0.5},
            ],
            remappings=[
                ("/target_position", "/ar4/target_position"),
                ("/ar4_move_status", "/ar4/move_status"),
            ]
        )
    ])
