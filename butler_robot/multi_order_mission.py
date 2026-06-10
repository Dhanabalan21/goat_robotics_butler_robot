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
    "Reached Kitchen"
    )

    tables = [
        ("Table1", 1.0, 0.0),
        ("Table2", 1.5, 0.5),
        ("Table3", 2.0, 0.0),
    ]

    for name, x, y in tables:

        nav.get_logger().info(
            f"Delivering To {name}"
        )

        nav.navigate_to(x, y)

    nav.get_logger().info(
        "Returning Home"
    )

    nav.navigate_to(2.6, 2.0)

    nav.get_logger().info(
        "Multiple Order Delivery Completed"
    )

    nav.destroy_node()

    rclpy.shutdown()


if __name__ == '__main__':
    main()
