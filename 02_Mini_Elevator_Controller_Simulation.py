import time

class Elevator:
    def __init__(self, total_floors=10):
        self.current_floor = 1
        self.direction = "idle"
        self.requests = []  # List of requested floors
        self.total_floors = total_floors
        self.idle_timer = 0
        self.IDLE_THRESHOLD = 3  # Ticks before returning to ground

    def request_floor(self, direction, floor):
        """
        Add a new floor request with direction.
        Args:
            direction (str): 'up' or 'down' (used for future optimization contexts)
            floor (int): The target floor number
        """
        if 1 <= floor <= self.total_floors:
            if floor not in self.requests:
                self.requests.append(floor)
                # Sort requests to optimize path (simple LOOK algorithm baseline)
                self.requests.sort()
            # Reset idle timer on new request
            self.idle_timer = 0
        else:
            print(f"Invalid floor number: {floor}")

    def step(self):
        """Move one floor toward the next optimal request."""
        
        # 1. Check for idle return
        if not self.requests:
            if self.current_floor != 1:
                self.idle_timer += 1
                if self.idle_timer > self.IDLE_THRESHOLD:
                    # Time to return to ground
                    self.requests.append(1)
            self.direction = "idle"
            return

        self.idle_timer = 0  # detailed: active, so not idle

        # 2. Optimization Logic (LOOK algorithm simplified)
        # Determine target based on current direction and requests
        target = None
        
        if self.direction == "up":
            # Find next floor strictly above current
            higher = [r for r in self.requests if r >= self.current_floor]
            if higher:
                target = higher[0]  # Closest higher floor
            else:
                # No higher requests, switch direction if there are lower ones
                lower = [r for r in self.requests if r < self.current_floor]
                if lower:
                    target = lower[-1] # Farthest lower floor (or start moving down)
                    
        elif self.direction == "down":
            # Find next floor strictly below current
            lower = [r for r in self.requests if r <= self.current_floor]
            if lower:
                target = lower[-1] # Closest lower floor
            else:
                # No lower requests, switch direction
                higher = [r for r in self.requests if r > self.current_floor]
                if higher:
                    target = higher[0]

        # Initial state or idle switch
        if target is None:
            # Pick the nearest request
            # Simple heuristic: just pick the first one since we sorted them
            # Ideally: check distance
            if not self.requests:
                 return # Should include simple return here
            
            # Simple strategy: Just go to the first request in sorted list
            # But better: find nearest
            nearest = min(self.requests, key=lambda x: abs(x - self.current_floor))
            target = nearest

        # 3. Move
        if target > self.current_floor:
            self.current_floor += 1
            self.direction = "up"
        elif target < self.current_floor:
            self.current_floor -= 1
            self.direction = "down"
        else:
            # 4. Arrival
            # Reached target
            # Remove this floor from requests
            if self.current_floor in self.requests:
                self.requests.remove(self.current_floor)
                print(f"Opening doors at floor {self.current_floor}")
            
            if not self.requests:
                self.direction = "idle"

    def status(self):
        """Return the elevator’s current state."""
        return {
            "floor": self.current_floor,
            "direction": self.direction,
            "requests": list(self.requests),
            "idle_timer": self.idle_timer
        }

def main():
    e = Elevator()
    
    print("--- Scenario 1: Basic Request ---")
    e.request_floor("up", 5)
    e.request_floor("down", 2) # Should visit 5 then 2 (if we were at 1 going up)
    
    # Let's simulate ticks
    for _ in range(15):
        print(f"Tick: {e.status()}")
        e.step()
        # time.sleep(0.5)

    print("\n--- Scenario 2: Optimization (LOOK) ---")
    # Reset
    e = Elevator()
    e.current_floor = 1
    # Adding requests: 8, 3
    # Path should be 1 -> 3 -> 8 (efficient up)
    e.request_floor("up", 8)
    e.request_floor("up", 3)
    
    for _ in range(10):
        print(f"Tick: {e.status()}")
        e.step()

    print("\n--- Scenario 3: Idle Return ---")
    # Elevator is at floor 8 from previous loop roughly.
    # Should become idle, wait check threshold, then go to 1.
    for _ in range(15):
        print(f"Tick: {e.status()}")
        e.step()

if __name__ == "__main__":
    main()