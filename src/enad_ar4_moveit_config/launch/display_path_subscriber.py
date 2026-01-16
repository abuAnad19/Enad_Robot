#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from moveit_msgs.msg import DisplayTrajectory
from trajectory_msgs.msg import JointTrajectoryPoint
import time

class SimplePathSubscriber(Node):
    def __init__(self):
        super().__init__('simple_path_subscriber')
        
        # Subscribe to the display_planned_path topic
        self.subscription = self.create_subscription(
            DisplayTrajectory,
            '/display_planned_path',
            self.path_callback,
            10
        )
        self.get_logger().info("✅ Subscribed to /display_planned_path")
        self.get_logger().info("📋 Now plan a motion in RViz to see data...")
        
        # Counter for received messages
        self.message_count = 0
    
    def path_callback(self, msg):
        self.message_count += 1
        self.get_logger().info(f"\n📦 Received message #{self.message_count}")
        
        # Check if we have trajectories
        if not msg.trajectory:
            self.get_logger().warning("❌ No trajectories in message")
            return
        
        # Get the first trajectory (usually there's only one)
        trajectory = msg.trajectory[0]
        joint_trajectory = trajectory.joint_trajectory
        
        # Display basic info
        self.get_logger().info(f"🤖 Robot model ID: {msg.model_id}")
        self.get_logger().info(f"🔄 Number of joints: {len(joint_trajectory.joint_names)}")
        self.get_logger().info(f"📈 Trajectory points: {len(joint_trajectory.points)}")
        
        # Show joint names
        self.get_logger().info(f"🔧 Joints: {', '.join(joint_trajectory.joint_names)}")
        
        # Show first and last point (if available)
        if joint_trajectory.points:
            first_point = joint_trajectory.points[0]
            last_point = joint_trajectory.points[-1]
            
            # Show positions for first 3 joints
            if len(first_point.positions) >= 3:
                self.get_logger().info(f"📍 Start positions (first 3 joints): {first_point.positions[:3]}")
                self.get_logger().info(f"🎯 End positions (first 3 joints): {last_point.positions[:3]}")
            
            # Show timing info
            if hasattr(first_point, 'time_from_start'):
                self.get_logger().info(f"⏱️  Duration: {last_point.time_from_start.sec}.{last_point.time_from_start.nanosec:09d}s")

def main(args=None):
    rclpy.init(args=args)
    
    node = SimplePathSubscriber()
    
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        node.get_logger().info("\n👋 Shutting down subscriber...")
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()