# Butler Robot Navigation System

## Overview

This project implements an autonomous restaurant delivery robot using ROS 2 Humble, Nav2, AMCL, and Gazebo.

The robot receives orders and autonomously navigates between Home, Kitchen, and Customer Tables while handling delivery, timeout, cancellation, and multi-order scenarios.

---

## Technologies Used

- ROS 2 Humble
- Nav2
- AMCL Localization
- Gazebo Simulation
- Python
- Action Client (NavigateToPose)

---

## Architecture

Order Manager
        |
        v
Mission Executor
        |
        v
Navigation Client
        |
        v
Nav2 NavigateToPose
        |
        v
AMCL + Planner + Controller

---

## Package Structure

butler_robot/

├── config.py

├── navigation_client.py

├── mission_executor.py

├── mission_manager.py

├── order_manager.py

├── kitchen_timeout_mission.py

├── table_timeout_mission.py

├── cancellation_mission.py

├── multi_order_mission.py

├── multi_order_timeout_mission.py

└── multi_order_cancellation_mission.py

---

## Map Locations

| Location | X | Y |
|-----------|------|------|
| Home | 2.6 | 2.0 |
| Kitchen | 1.5 | 1.5 |
| Table1 | 1.0 | 0.0 |
| Table2 | 1.5 | 0.5 |
| Table3 | 2.0 | 0.0 |

---

## Test Cases

### TC1 – Single Order Delivery

Home → Kitchen → Table1 → Home

### TC2 – Kitchen Timeout

Home → Kitchen → Timeout → Home

### TC3 – Kitchen Pickup + Table Timeout

Home → Kitchen → Table1 → Kitchen → Home

### TC4 – Cancellation During Table Delivery

Home → Kitchen → Cancel → Kitchen → Home

### TC5 – Multiple Order Delivery

Home → Kitchen → Table1 → Table2 → Table3 → Home

### TC6 – Multiple Order Delivery with Table Timeout

Home → Kitchen → Table1(Timeout) → Table2 → Table3 → Kitchen → Home

### TC7 – Multiple Order Delivery with Order Cancellation

Home → Kitchen → Table1 → Skip(Table2) → Table3 → Kitchen → Home

---

## Build

```bash
cd ~/butler_ws

colcon build --packages-select butler_robot

source install/setup.bash
```

## Run

```bash
ros2 run butler_robot mission_executor
```

---

## Future Improvements

- State Machine Based Mission Manager
- Dynamic Table Registration
- Database Integration
- Multi-Robot Fleet Management
- Real Robot Deployment
## Navigation Workflow

1. Receive order request.
2. Navigate from Home to Kitchen.
3. Collect food from Kitchen.
4. Navigate to customer table(s).
5. Handle timeout or cancellation scenarios.
6. Return to Kitchen if required.
7. Return to Home position.

## ROS2 Concepts Used

- ROS2 Nodes
- Nav2 Navigation Stack
- Action Client (NavigateToPose)
- AMCL Localization
- Gazebo Simulation
- Occupancy Grid Map
- Lifecycle Nodes
- Costmaps
- TF Transform Tree

## Test Case Results

| Test Case | Status |
|------------|---------|
| TC1 | PASS |
| TC2 | PASS |
| TC3 | PASS |
| TC4 | PASS |
| TC5 | PASS |
| TC6 | PASS |
| TC7 | PASS |

## Assumptions

- Kitchen and table coordinates are predefined.
- Robot starts from Home position.
- Confirmation events are simulated using timeout logic.
- Gazebo is used for simulation.
- Nav2 NavigateToPose is used for navigation.
