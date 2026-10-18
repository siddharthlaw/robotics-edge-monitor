import time
import random

# Identify the simulated robot
robot_id = "robot_01"

# Initial battery level
battery = 100

print("Starting robot simulator...")
print("Press Ctrl+C to stop.\n")

try:
    while battery > 0:

        # Simulate robot speed between 0 and 0.8 m/s
        speed = round(random.uniform(0.0, 0.8), 2)

        # Simulate battery consumption
        battery = max(0, battery - random.choice([0,1]))

        # Determine robot status
        if speed > 0.1:
            status = "MOVING"
        else:
            status = "IDLE"

        # Print robot telemetry
        print(
            f"Robot ID: {robot_id} | "
            f"Battery: {battery}% | "
            f"Speed: {speed} m/s | "
            f"Status: {status}"
        )

        # Wait one second before generating the next reading
        time.sleep(1)

except KeyboardInterrupt:
    print("\nRobot simulator stopped.")