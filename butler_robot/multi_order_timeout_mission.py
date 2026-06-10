import time
import rclpy

from butler_robot.navigation_client import NavigationClient


def main():

    rclpy.init()

    nav = NavigationClient()

    nav.get_logger().info(
        "Going To Kitchen"
    )

    nav.navigate_to(1.5, 1.5)

    nav.get_logger().info(
        "Delivering To Table1"
    )

    nav.navigate_to(1.0, 0.0)

    nav.get_logger().info(
        "Waiting For Confirmation"
    )

    time.sleep(5)

    nav.get_logger().info(
        "No Confirmation From Table1"
    )

    nav.get_logger().info(
        "Proceeding To Table2"
    )

    nav.navigate_to(1.5, 0.5)

    nav.get_logger().info(
        "Delivering To Table3"
    )

    nav.navigate_to(2.0, 0.0)

    nav.get_logger().info(
        "Returning To Kitchen"
    )

    nav.navigate_to(1.5, 1.5)

    nav.get_logger().info(
        "Returning Home"
    )

    nav.navigate_to(2.6, 2.0)

    nav.get_logger().info(
        "Multiple Order Timeout Mission Completed"
    )

    nav.destroy_node()

    rclpy.shutdown()


if __name__ == '__main__':
    main()
