import rclpy

from butler_robot.navigation_client import NavigationClient


def main():

    rclpy.init()

    nav = NavigationClient()

    nav.get_logger().info(
        "Going To Kitchen"
    )

    nav.navigate_to(2.0, 2.0)

    nav.get_logger().info(
        "Going To Table1"
    )

    nav.get_logger().info(
        "Order Cancelled During Delivery"
    )

    nav.get_logger().info(
        "Returning To Kitchen"
    )

    nav.navigate_to(2.0, 2.0)

    nav.get_logger().info(
        "Returning Home"
    )

    nav.navigate_to(2.6, 2.0)

    nav.get_logger().info(
        "Cancellation Mission Completed"
    )

    nav.destroy_node()

    rclpy.shutdown()


if __name__ == '__main__':
    main()
