#include <rclcpp/rclcpp.hpp>
#include <geometry_msgs/msg/point.hpp>
#include <trajectory_msgs/msg/joint_trajectory.hpp>
#include <trajectory_msgs/msg/joint_trajectory_point.hpp>
#include <vector>

class AR4IKXYZNode : public rclcpp::Node
{
public:
  AR4IKXYZNode() : Node("ar4_ik_xyz_node")
  {
    traj_pub_ = this->create_publisher<trajectory_msgs::msg::JointTrajectory>(
      "/joint_trajectory_controller/joint_trajectory", 10);

    timer_ = this->create_wall_timer(
      std::chrono::seconds(2),
      std::bind(&AR4IKXYZNode::sendPath, this));

    RCLCPP_INFO(this->get_logger(), "AR4 IK XYZ Node Started");
  }

private:
  /* ===== IK Solver (مبسط – للتجربة والمحاكاة) ===== */
  std::vector<double> inverseKinematics(double x, double y, double z)
  {
    /*
      ⚠️ هذا IK تقريبي للتجربة في Gazebo
      في الإنتاج يتم استبداله بـ:
      - MoveIt 2
      - analytical IK
    */

    double joint_1 = atan2(y, x);       // Base rotation
    double joint_2 = -1.0 + z;           // Shoulder (تقريبي)
    double joint_3 = 1.2 - z;            // Elbow
    double joint_4 = 0.0;
    double joint_5 = 1.57;               // Torch vertical
    double joint_6 = 0.0;

    return {joint_1, joint_2, joint_3, joint_4, joint_5, joint_6};
  }

  /* ===== إرسال مسار متعدد النقاط ===== */
    void sendPath()
    {
    trajectory_msgs::msg::JointTrajectory traj;
    traj.joint_names = {
        "joint_1", "joint_2", "joint_3",
        "joint_4", "joint_5", "joint_6"
    };

    // نقطة XYZ واحدة للاختبار
    double x = 0.45;
    double y = 0.10;
    double z = 0.30;

    auto joints = inverseKinematics(x, y, z);

    trajectory_msgs::msg::JointTrajectoryPoint point;
    point.positions = joints;

    // ⚠️ مهم جداً
    point.time_from_start =
        rclcpp::Duration::from_seconds(3.0);

    traj.points.clear();
    traj.points.push_back(point);

    traj.header.stamp = this->now();

    traj_pub_->publish(traj);

    RCLCPP_INFO(this->get_logger(), "IK joint command sent");
    }


  rclcpp::Publisher<trajectory_msgs::msg::JointTrajectory>::SharedPtr traj_pub_;
  rclcpp::TimerBase::SharedPtr timer_;
};

int main(int argc, char **argv)
{
  rclcpp::init(argc, argv);
  rclcpp::spin(std::make_shared<AR4IKXYZNode>());
  rclcpp::shutdown();
  return 0;
}
