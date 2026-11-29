import json

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class EdgeMonitor(Node):

    def __init__(self):
        super().__init__('edge_monitor')

        self.subscription = self.create_subscription(
            String,
            '/robot/telemetry',
            self.telemetry_callback,
            10
        )

        self.get_logger().info(
            'Edge Monitor started. Waiting for robot telemetry...'
        )

    def telemetry_callback(self, msg):
        try:
            telemetry = json.loads(msg.data)

            robot_id = telemetry['robot_id']
            timestamp = telemetry['timestamp']
            battery = float(telemetry['battery_percent'])
            if battery < 20:   
                self.get_logger().warning(f'LOW BATTERY WARNING: {battery:.1f}%')

            speed = float(telemetry['speed_mps'])
            status = telemetry['status']

            self.get_logger().info(
                f'Robot: {robot_id} | '
                f'Battery: {battery:.1f}% | '
                f'Speed: {speed:.2f} m/s | '
                f'Status: {status} | '
                f'Timestamp: {timestamp}'
            )

        except (
            json.JSONDecodeError,
            KeyError,
            TypeError,
            ValueError
        ) as error:
            self.get_logger().warning(
                f'Unable to process telemetry message: {error}'
            )


def main(args=None):
    rclpy.init(args=args)
    node = EdgeMonitor()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()