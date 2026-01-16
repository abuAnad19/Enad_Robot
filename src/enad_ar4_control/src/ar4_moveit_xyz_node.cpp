#include <rclcpp/rclcpp.hpp>
#include <geometry_msgs/msg/pose.hpp>
#include <moveit/move_group_interface/move_group_interface.hpp>

class AR4MoveItXYZNode : public rclcpp::Node
{
public:

  AR4MoveItXYZNode(): Node("ar4_moveit_xyz_node"),
    move_group_(std::shared_ptr<rclcpp::Node>(this), "ar_manipulator")
  {
    move_group_.setPlanningTime(5.0);
    move_group_.setMaxVelocityScalingFactor(0.2);
    move_group_.setMaxAccelerationScalingFactor(0.2);

    target_sub_ = this->create_subscription<geometry_msgs::msg::Pose>(
      "/ar4/target_pose", 10,
      std::bind(&AR4MoveItXYZNode::poseCallback, this, std::placeholders::_1));

    RCLCPP_INFO(this->get_logger(), "AR4 MoveIt XYZ IK Node started");
  }

private:
  void poseCallback(const geometry_msgs::msg::Pose::SharedPtr msg)
  {
    RCLCPP_INFO(this->get_logger(),
      "Received XYZ: [%.3f %.3f %.3f]",
      msg->position.x, msg->position.y, msg->position.z);

    move_group_.setPoseTarget(*msg);

    moveit::planning_interface::MoveGroupInterface::Plan plan;
    bool success =
      (move_group_.plan(plan) ==
       moveit::core::MoveItErrorCode::SUCCESS);

    if (success)
    {
      move_group_.execute(plan);
      RCLCPP_INFO(this->get_logger(), "IK solution executed");
    }
    else
    {
      RCLCPP_WARN(this->get_logger(), "IK failed for this pose");
    }
  }

  moveit::planning_interface::MoveGroupInterface move_group_;
  rclcpp::Subscription<geometry_msgs::msg::Pose>::SharedPtr target_sub_;
};

int main(int argc, char **argv)
{
  rclcpp::init(argc, argv);
  rclcpp::spin(std::make_shared<AR4MoveItXYZNode>());
  rclcpp::shutdown();
  return 0;
}
