import json
import random
from datetime import datetime, timezone

import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class RobotTelemetryPublisher(Node):

    def __init__(self):
        super().__init__("robot_telemetry_publisher")

        # Create a publisher for robot telemetry
        self.publisher_= self.create_publisher(
            String,
            "/robot/telemetry",
            10
        )

        # Initial robot values
        self.robot_id = "robot_01"
        self.battery = 100.0
        self.max_speed = 0.8

        #Publish telemetry every second
        self.timer = self.create_timer(
            1.0,
            self.publish_telemetry
        )

        self.get_logger().info(
            "Robot telemetry publisher started"
        )


    def publish_telemetry(self):

        #Generate simulated robot speed
        speed = round(
            random.uniform(0.0, self.max_speed),
            2
        )

        # Simulate gradual battery consumption
        self.battery = max(
            0.0,
            self.battery - 0.1
        )

        # Determine operating status
        if self.battery == 0.0:
            status = "STOPPED"
            speed = 0.0
        elif speed >0.1:
            status = "MOVING"
        else:
            status = "IDLE"

        # Generate timestamp 
        timestamp = datetime.now(
            timezone.utc
        ).isoformat()

        # Create structured telemetry 
        telemetry = {
            "robot_id": self.robot_id,
            "timestamp": timestamp,
            "battery_percent": round(self.battery, 1),
            "speed_mps": speed,
            "status": status
        }

        # Convert the dictionary into a JSON string
        message = String()
        message.data = json.dumps(telemetry)

        # Publish the message to the ROS 2 topic
        self.publisher_.publish(message)

        self.get_logger().info(
            f"Published telemetry: {message.data}"
        )

def main(args=None):

    rclpy.init(args=args)

    node = RobotTelemetryPublisher()

    try: 
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()


