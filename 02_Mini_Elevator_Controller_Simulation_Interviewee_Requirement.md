## Problem Statement
You are tasked to simulate a simplified elevator system for a building with 10 floors (1–10).

The elevator can move up or down one floor at a time, and should handle requests from users calling the elevator from any floor.

Refer to file (02_Mini_Elevator_Controller_Simulation.py), and implement based on the Functional Requirement given.

## Functional Requirement
1. The system should have an Elevator class that:
    - Keeps track of:
        - Current floor
        - Direction (up, down, or idle)
        - Pending requests (floors to visit)
    - Has methods to:
        - request_floor(floor_number) — add a new floor request
        - step() — move one floor toward the next requested floor
        - status() — return current floor, direction, and pending requests
2. Start the elevator at floor 1, idle.
3. When a request is made:
    - Add it to the request queue.
    - Elevator should move toward it step by step (one floor per tick).
4. After reaching the floor, remove it from the queue.
5. Optimize request handling:
    - When moving up, prioritize higher floors first.
    - When moving down, prioritize lower floors first.
6. If idle for certain amount of time, move elevator to floor 1
7. Enhance request_floor to input direction, then floor number