from environment import Environment, HazzardObject, Transition, Move

class Coordinate:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y
    def __lt__(self, other):
        if self.x == other.x:
            return self.y < other.y
        return self.x < other.x
    def __hash__(self):
        return hash((self.x, self.y))
    def __repr__(self):
        return f"Coordinate({self.x}, {self.y})"
    
    def update(self, dx, dy):
        self.x += dx
        self.y += dy

class KuRobo:
    def __init__(self, coordinate):
        self.environment = Environment()
        self.position = coordinate
        self.object = HazzardObject()
        self.transition = Transition()
        from policy_module.policy import Policy
        self.policy = Policy()
        self.current_path = []
        self.current_target = None
        self.total_objects = 0
        self.object_position = []
    
    def initiate_human_space(self):
        self.environment.create_human_space(20, 40, 0, 30)
        self.environment.create_human_space(60, 70, 0, 30)
        self.environment.create_human_space(60, 70, 60, 80)

    def initiate_hazard_objects(self):
        self.environment.assign_objects()
        self.total_objects = self.environment.count_objects()

    def place_obstacles(self, num_obstacles=10):
        self.environment.place_random_obstacles(num_obstacles)

    def drive(self, iteration, performance):
        steps = 0
        print(f"\nRobot starting at position: ({self.position.x}, {self.position.y})")
        while steps < iteration:
            if self.drive_one_step(performance):
                steps += 1
            else:
                break

    def drive_one_step(self, performance):
        if not self.current_path or self.position == self.current_target:
            self.current_path = self.policy.shortest_path(
                self.environment, self.position, HazzardObject.object
            )
            
            if not self.current_path:
                print("No more objects found!")
                return False
                
            self.current_target = self.current_path[-1]
            path_length = len(self.current_path) - 1
            print(f"\nNew path found: {path_length} steps to object at {(self.current_target.x,self.current_target.y)}\n")
            self.object_position.append(self.current_target)
            print(f"Path: {[f'({p.x},{p.y})' for p in self.current_path]}\n")
        
        if len(self.current_path) < 2:
            self.collect_action(performance)
            self.current_path = []
            return True
            
        next_pos = self.current_path[1]
        dx, dy = next_pos.x - self.position.x, next_pos.y - self.position.y
        
        if self.is_valid_move(next_pos.x, next_pos.y):
            old_pos = Coordinate(self.position.x, self.position.y)
            self.update_position(dx, dy)
            self.transition.save_sequence(self.position)
            performance.steps_taken += 1
            
            print(f"Robot Moved: ({old_pos.x},{old_pos.y}) -> ({self.position.x},{self.position.y})")
            self.current_path.pop(0)
            if self.perception(self.position) == HazzardObject.object:
                self.collect_action(performance)
                self.current_path = []
            return True
            
        print("Invalid move! Recalculating path...")
        self.current_path = []
        return self.drive_one_step(performance)

    def is_valid_move(self, x, y):
        cell_value = self.perception(Coordinate(x, y))
        return (0 <= x < self.environment.height_x and 
                0 <= y < self.environment.width_y and 
                cell_value != HazzardObject.human_space and
                cell_value != HazzardObject.obstacle)

    def collect_action(self, performance):
        if self.perception(self.position) == HazzardObject.object:
            self.environment.set_cell_value(self.position.x, self.position.y, HazzardObject.clean)
            performance.objects_collected += 1
            self.transition.save_sequence(self.position)
            print(f"OBJECT COLLECTED at position {(self.position.x, self.position.y)}! Total: {performance.objects_collected}/{self.total_objects}")

    def perception(self, coordinate):
        return self.environment.get_cell_value(coordinate.x, coordinate.y)

    def update_position(self, dx, dy):
        self.position.update(dx, dy)

    def display_state(self):
        self.environment.display_env()