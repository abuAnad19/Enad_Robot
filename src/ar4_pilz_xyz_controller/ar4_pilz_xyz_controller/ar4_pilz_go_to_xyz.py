#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Point, Pose
from std_msgs.msg import String
import sys
import threading

class AR4MoveItController(Node):
    def __init__(self):
        super().__init__('ar4_moveit_controller')
        
        # محاولة استيراد MoveIt
        self.moveit_available = False
        self.move_group = None
        
        try:
            import moveit_commander
            import moveit_msgs.msg
            
            # تهيئة MoveIt
            moveit_commander.roscpp_initialize(sys.argv)
            
            robot = moveit_commander.RobotCommander()
            scene = moveit_commander.PlanningSceneInterface()
            
            # استخدم اسم مجموعة الذراع الصحيح للـ AR4
            self.move_group = moveit_commander.MoveGroupCommander("ar4_arm")
            
            # ضبط الإعدادات
            self.move_group.set_planning_time(5.0)
            self.move_group.set_max_velocity_scaling_factor(0.3)
            self.move_group.set_planner_id("RRTConnect")
            
            self.moveit_available = True
            self.get_logger().info('✅ MoveIt initialized successfully!')
            
        except Exception as e:
            self.get_logger().error(f'❌ MoveIt initialization failed: {e}')
            self.get_logger().info('⚠️ Running in visualization mode only')
        
        # المشتركون
        self.create_subscription(
            Point,
            '/ar4/target_position',
            self.target_callback,
            10
        )
        
        self.create_subscription(
            String,
            '/ar4_override',
            self.override_callback,
            10
        )
        
        # الناشر
        self.status_pub = self.create_publisher(String, '/ar4/move_status', 10)
        
        self.is_moving = False
        self.get_logger().info('🚀 AR4 Controller Ready')
        self.publish_status("Ready")
    
    def target_callback(self, msg):
        if self.is_moving:
            self.get_logger().warn('Already moving')
            return
        
        self.get_logger().info(f'🎯 Target: [{msg.x:.3f}, {msg.y:.3f}, {msg.z:.3f}]')
        
        if self.moveit_available:
            # تشغيل في خيط منفصل
            thread = threading.Thread(
                target=self.move_with_moveit,
                args=(msg.x, msg.y, msg.z)
            )
            thread.start()
        else:
            self.publish_status("MoveIt not available")
    
    def move_with_moveit(self, x, y, z):
        self.is_moving = True
        
        try:
            self.publish_status(f"Planning to [{x:.2f}, {y:.2f}, {z:.2f}]")
            
            # إنشاء وضعية مستهدفة
            target_pose = Pose()
            target_pose.position.x = x
            target_pose.position.y = y
            target_pose.position.z = z
            target_pose.orientation.w = 1.0  # اتجاه محايد
            
            # تعيين الهدف
            self.move_group.set_pose_target(target_pose)
            
            # التخطيط
            self.publish_status("Planning...")
            success = self.move_group.plan()
            
            if success[0]:
                # التنفيذ
                self.publish_status("Executing...")
                self.move_group.execute(success[1], wait=True)
                self.publish_status(f"✅ Reached [{x:.2f}, {y:.2f}, {z:.2f}]")
                self.get_logger().info(f'Movement completed successfully')
            else:
                self.publish_status("❌ Planning failed")
                self.get_logger().error('Planning failed')
                
        except Exception as e:
            self.get_logger().error(f'MoveIt error: {e}')
            self.publish_status(f"Error: {str(e)[:50]}")
        finally:
            self.is_moving = False
            if self.move_group:
                self.move_group.stop()
                self.move_group.clear_pose_targets()
    
    def override_callback(self, msg):
        cmd = msg.data.lower()
        self.get_logger().info(f'Command: {cmd}')
        
        if cmd == 'stop' and self.move_group:
            self.move_group.stop()
            self.is_moving = False
            self.publish_status("⏹️ Stopped")
        elif cmd == 'home':
            self.target_callback(Point(x=0.0, y=0.0, z=0.3))
        elif cmd == 'status':
            if self.move_group:
                pose = self.move_group.get_current_pose().pose
                self.publish_status(f"Position: [{pose.position.x:.3f}, {pose.position.y:.3f}, {pose.position.z:.3f}]")
    
    def publish_status(self, message):
        msg = String()
        msg.data = message
        self.status_pub.publish(msg)

def main():
    rclpy.init()
    node = AR4MoveItController()
    
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        node.get_logger().info('Shutting down...')
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
