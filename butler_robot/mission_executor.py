import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient

from nav2_msgs.action import NavigateToPose
from geometry_msgs.msg import PoseStamped


class MissionExecutor(Node):

    def __init__(self):
        super().__init__('mission_executor')

        self.client = ActionClient(
            self,
            NavigateToPose,
            '/navigate_to_pose'
        )

        self.waypoints = [
            ("Home", 2.6, 2.0),
            ("Kitchen", 2.0, 2.0),
            ("Table1", 1.0, 0.0),
            ("Home", 2.6, 2.0),
        ]

        self.current_index = 0

        self.client.wait_for_server()

        self.send_next_goal()

    def send_next_goal(self):

        if self.current_index >= len(self.waypoints):
            self.get_logger().info("Mission Completed")
            rclpy.shutdown()
            return

        name, x, y = self.waypoints[self.current_index]

        self.get_logger().info(
            f"Going to {name}: ({x}, {y})"
        )

        goal_msg = NavigateToPose.Goal()

        goal_msg.pose = PoseStamped()
        goal_msg.pose.header.frame_id = "map"

        goal_msg.pose.pose.position.x = x
        goal_msg.pose.pose.position.y = y
        goal_msg.pose.pose.orientation.w = 1.0

        future = self.client.send_goal_async(goal_msg)

        future.add_done_callback(
            self.goal_response_callback
        )

    def goal_response_callback(self, future):

        goal_handle = future.result()

        if not goal_handle.accepted:
            self.get_logger().info("Goal Rejected")
            rclpy.shutdown()
            return

        self.get_logger().info("Goal Accepted")

        result_future = goal_handle.get_result_async()

        result_future.add_done_callback(
            self.result_callback
        )

    def result_callback(self, future):

        self.get_logger().info("Waypoint Reached")

        self.current_index += 1

        self.send_next_goal()


def main(args=None):

    rclpy.init(args=args)

    node = MissionExecutor()

    rclpy.spin(node)


if __name__ == '__main__':
    main()
