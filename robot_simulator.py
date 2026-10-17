# Create a refined Robot simulator in Python for replicating real world scenario receiving Mobile Robot Data

import time
import random
from datetime import datetime, timezone

# Robot configuration
ROBOT_ID = "robot_01"
MAX_SPEED = 1.2             # metres per second
BATTERY_DRAIN = 1           # percentage points per cycle
UPDATE_INTERVAL = 1         # seconds

# Initial robot state
battery = 100

print("Starting Day 3 robot simulator...")
print("Press Ctrl+C to stop.\n")

try:
    while battery > 0:

        # Generate a simulated robot speed
        speed = round(random.uniform(0.0, MAX_SPEED), 2)

        # Reduce battery by a controlled amount 
        battery = max(0, battery - BATTERY_DRAIN)

        # Determine robot status
        if battery == 0:
            status = "STOPPED"
            speed = 0.0
        elif speed > 0.1: 
            status = "MOVING"
        else:
            status = "IDLE"

        # Generate a UTC timestamp
        timestamp = datetime.now(timezone.utc).isoformat()

        # Store telemetry in a structured dictionary
        telemetry = {
            "robot_id": ROBOT_ID,
            "timestamp": timestamp,
            "battery_percent": battery, 
            "speed_mps": speed,
            "status": status
        }

        # Print the telemetry
        print(telemetry)

        # Wait before generating the next reading
        time.sleep(UPDATE_INTERVAL)

        # Wait one second before generating the next reading
        time.sleep(UPDATE_INTERVAL)

except KeyboardInterrupt:
    print("\nRobot simulator stopped.")