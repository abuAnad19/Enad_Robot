#include <rclcpp/rclcpp.hpp>
#include <trajectory_msgs/msg/joint_trajectory.hpp>
#include <trajectory_msgs/msg/joint_trajectory_point.hpp>

class AR4GazeboInputNode : public rclcpp::Node
{
public:
  AR4GazeboInputNode() : Node("ar4_gazebo_input_node")
  {
    publisher_ = this->create_publisher<trajectory_msgs::msg::JointTrajectory>(
      "/joint_trajectory_controller/joint_trajectory", 10);

    timer_ = this->create_wall_timer(
      std::chrono::seconds(2),
      std::bind(&AR4GazeboInputNode::sendTrajectory, this));
  }

private:
  void sendTrajectory()
  {
    trajectory_msgs::msg::JointTrajectory traj;
    traj.joint_names = {
      "joint_1",
      "joint_2",
      "joint_3",
      "joint_4",
      "joint_5",
      "joint_6"
    };

    trajectory_msgs::msg::JointTrajectoryPoint point;
    point.positions = {
      1.0,
      -1.2,
      1.0,
      0.0,
      1.57,
      0.0
    };

    point.time_from_start = rclcpp::Duration::from_seconds(3.0);

    traj.points.push_back(point);
    traj.header.stamp = this->now();

    publisher_->publish(traj);
    RCLCPP_INFO(this->get_logger(), "Trajectory sent to Gazebo");
  }

  rclcpp::Publisher<trajectory_msgs::msg::JointTrajectory>::SharedPtr publisher_;
  rclcpp::TimerBase::SharedPtr timer_;
};

int main(int argc, char **argv)
{
  rclcpp::init(argc, argv);
  rclcpp::spin(std::make_shared<AR4GazeboInputNode>());
  rclcpp::shutdown();
  return 0;
}
