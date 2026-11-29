# Robotics Edge Monitor
### ROS 2-Based Robot Telemetry and Health Monitoring

**Robotics Edge Monitor** is a robotics integration project focused on collecting robot telemetry and building a foundation for monitoring robot health in an edge computing environment.

The project uses **ROS 2 Jazzy and Python** to simulate a robot, publish telemetry, and establish communication between robotic software components. The goal is to progressively develop a monitoring platform that can identify abnormal operating conditions and generate alerts.

This project demonstrates foundational skills in robotics software integration, ROS 2 communication, telemetry processing, and edge robotics architecture.

---

## Project Objectives

- Simulate robot operating conditions and generate telemetry.
- Publish robot telemetry through ROS 2 topics.
- Structure telemetry as JSON messages for downstream processing.
- Build a modular ROS 2 architecture that separates telemetry generation from monitoring.
- Develop robot health monitoring capabilities, including low-battery detection and stale-telemetry detection.
- Establish a foundation for future integration with physical robots and edge computing devices.

## Current Features

- **Robot telemetry simulation:** Generates simulated robot operating data.
- **ROS 2 publisher:** Publishes telemetry using ROS 2 topics.
- **JSON telemetry messages:** Includes robot ID, timestamp, battery percentage, speed, and operating status.
- **Operating status:** Simulates `MOVING`, `IDLE`, and `STOPPED` states.
- **Modular software structure:** Uses a ROS 2 Python package to organize robot telemetry functionality.

> **Current implementation:** Robot telemetry is simulated in software. Physical robot integration, hardware deployment, and edge-device deployment are not yet implemented.

## System Architecture

The initial architecture separates telemetry generation from downstream monitoring.

```text
+---------------------------+
|   Simulated Robot         |
|                           |
| - Battery Percentage      |
| - Speed                   |
| - Operating Status        |
| - Timestamp               |
+-------------+-------------+
              |
              v
+---------------------------+
|   ROS 2 Telemetry         |
|   Publisher               |
|                           |
| Publishes JSON messages   |
+-------------+-------------+
              |
              v
+---------------------------+
| ROS 2 Topic               |
| /robot/telemetry          |
+-------------+-------------+
              |
              v
+---------------------------+
| Robot Health Monitor      |
|                           |
| Planned functionality:    |
| - Low-battery alerts      |
| - Stale-telemetry alerts  |
| - Health status reporting |
+---------------------------+
```

The telemetry publisher and ROS 2 topic are implemented. The monitoring component and its alerting functionality are planned enhancements.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Robot simulation and telemetry generation |
| ROS 2 Jazzy | Robotics middleware and inter-node communication |
| `rclpy` | Python interface for ROS 2 |
| `std_msgs/msg/String` | Transports serialized JSON telemetry |
| JSON | Structures telemetry data |
| Docker | Provides a containerized development environment |
| Git and GitHub | Source control and project documentation |

## Telemetry Data

The publisher sends telemetry messages to the `/robot/telemetry` topic.

Example message:

```json
{
  "robot_id": "robot_01",
  "timestamp": "2026-10-18T18:03:53.311677+00:00",
  "battery_percent": 70.2,
  "speed_mps": 0.64,
  "status": "MOVING"
}
```

### Telemetry fields

| Field | Description |
|---|---|
| `robot_id` | Identifier for the simulated robot |
| `timestamp` | UTC timestamp associated with the telemetry message |
| `battery_percent` | Simulated remaining battery percentage |
| `speed_mps` | Simulated robot speed in metres per second |
| `status` | Simulated operating state: `MOVING`, `IDLE`, or `STOPPED` |

The current implementation generates telemetry approximately once per second.

## Getting Started

### Prerequisites

- macOS or another supported development environment
- Docker Desktop
- ROS 2 Jazzy environment
- Git

This project was developed on a MacBook Air with an Apple Silicon processor using Docker and ROS 2 Jazzy.

### 1. Clone the repository

```bash
git clone https://github.com/siddharthlaw/robotics-edge-monitor.git
cd robotics-edge-monitor
```

### 2. Start the development container

If your existing development container is named `ros2-dev`, start it with:

```bash
docker start ros2-dev
```

Open a shell inside the container:

```bash
docker exec -it ros2-dev bash
```

**Note:** The commands above assume you have already created the development container and configured it to access the project workspace. A fresh installation may require additional Docker and workspace setup.

### 3. Source ROS 2

Inside the container, run:

```bash
source /opt/ros/jazzy/setup.bash
```

### 4. Build the ROS 2 package

```bash
cd /workspace/ros2_ws
colcon build --packages-select robot_monitor
```

Source the built workspace:

```bash
source /workspace/ros2_ws/install/setup.bash
```

### 5. Run the telemetry publisher

```bash
ros2 run robot_monitor telemetry_publish
```

The publisher should begin generating telemetry messages.

> **Executable name:** This command uses the executable name currently registered in the project. If you change the console entry point in `setup.py`, update the command accordingly and rebuild the package.

### 6. Inspect telemetry

Open another terminal on your Mac and enter the same running container:

```bash
docker exec -it ros2-dev bash
```

Source the ROS 2 environment:

```bash
source /opt/ros/jazzy/setup.bash
source /workspace/ros2_ws/install/setup.bash
```

List the available topics:

```bash
ros2 topic list
```

Inspect the telemetry messages:

```bash
ros2 topic echo /robot/telemetry --field data
```

The publisher must be running, and both terminals must use compatible ROS 2 networking and domain settings, for topic discovery to work.

## Development Roadmap

The project will evolve incrementally from basic telemetry publishing toward a more complete robotics monitoring platform.

- [x] Set up a ROS 2 development environment using Docker.
- [x] Create a ROS 2 Python package.
- [x] Implement simulated robot telemetry generation.
- [x] Publish JSON telemetry through a ROS 2 topic.
- [ ] Implement a ROS 2 subscriber for telemetry processing.
- [ ] Detect low battery conditions and generate alerts.
- [ ] Detect stale telemetry when messages stop arriving.
- [ ] Add automated tests for telemetry parsing and health rules.
- [ ] Add structured logging and health-status reporting.
- [ ] Explore integration with a dashboard for telemetry visualization.
- [ ] Evaluate deployment options for an edge computing device.
- [ ] Explore integration with physical robots and additional telemetry sources.

## Potential Applications

The architecture and concepts explored in this project are relevant to:

- Robot fleet health monitoring
- Robotics platform integration
- Industrial automation monitoring
- Edge robotics software
- Telemetry collection and processing
- Fault detection and operational observability

These are potential applications rather than validated deployments of the current implementation.

## Learning Outcomes

This project provides hands-on experience with:

- ROS 2 nodes, publishers, subscribers, and topics
- Python-based robotics software development
- Telemetry message design and JSON serialization
- Containerized robotics development
- Separation of telemetry generation and monitoring responsibilities
- Incremental development of robot health monitoring capabilities

## Author

**Siddharth Lawande**

Robotics & Automation | Robotics Platform Integration | Edge Robotics

[GitHub Profile](https://github.com/siddharthlaw)

Day 5 – ROS 2 Telemetry Monitoring
Include:

1. Architecture
- Robot simulator.
- ROS 2 publisher.
- ROS 2 topic.
- Edge Monitor subscriber.
2. Telemetry
- Robot ID.
- Battery percentage.
- Speed.
- Status.
- Timestamp.
3. Monitoring features
- JSON message processing.
- Robot status display.
- Low-battery warning.
4. Testing
- Publisher-subscriber communication.
- Topic inspection.
- Battery warning validation.
5. Future enhancements
- Communication-loss detection.
- Multiple robot monitoring.
- Fault detection.
- Telemetry logging.
- Edge-device deployment.

*This project is a work in progress. Features listed in the development roadmap are planned enhancements unless explicitly marked as completed.*
