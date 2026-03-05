"""
Main Robot Module - Main robot controller combining all modules
Simple and easy to understand
"""

from action_perception import RobotBrain
from performance import Performance


class RobotAgent:
    """Main robot agent that combines perception, action, and performance"""
    
    def __init__(self, environment):
        """Initialize robot agent"""
        self.environment = environment
        self.brain = RobotBrain(environment)
        self.performance = Performance()
        
        # Robot starting position
        import random
        self.x = environment.rows // 2
        self.y = environment.cols // 2
        
        # Find free starting position
        while not environment.is_free(self.x, self.y):
            self.x = random.randint(0, environment.rows - 1)
            self.y = random.randint(0, environment.cols - 1)
        
        self.visited = set()
        self.visited.add((self.x, self.y))
        
        self.steps_log = []
        
        # Set total objects for performance tracking
        total = environment.total_objects()
        self.performance.set_total_objects(total)
    
    def collect_if_object(self):
        """Try to collect object at current position"""
        if self.brain.perception.sense_object(self.x, self.y):
            success = self.brain.action.collect(self.x, self.y)
            
            if success:
                self.performance.add_collected()
                self.steps_log.append(f"({self.x},{self.y}) - COLLECTED OBJECT")
                return True
        
        return False
    
    def move_one_step(self):
        """Move robot one step"""
        # Check and collect if object present
        self.collect_if_object()
        
        # Get valid moves
        decision = self.brain.process_environment(self.x, self.y, self.visited)
        next_move = decision['next_move']
        
        if next_move is None:
            self.steps_log.append(f"({self.x},{self.y}) - STUCK, no valid moves")
            return False
        
        # Execute move
        next_x, next_y, direction = next_move
        success, new_pos = self.brain.action.move(self.x, self.y, next_x, next_y)
        
        if success:
            self.x, self.y = new_pos
            self.visited.add((self.x, self.y))
            self.performance.add_move()
            self.steps_log.append(f"MOVE {direction}: ({next_x},{next_y})")
            return True
        
        return False
    
    def is_at_edge(self):
        """Check if robot is at environment edge"""
        return (self.x == 0 or self.y == 0 or 
                self.x == self.environment.rows - 1 or 
                self.y == self.environment.cols - 1)
    
    def run_simulation(self, max_steps=100):
        """Run robot simulation for max_steps"""
        steps = 0
        
        while steps < max_steps and not self.is_at_edge():
            if not self.move_one_step():
                break
            steps += 1
        
        return self.steps_log
    
    def get_performance_report(self):
        """Get robot performance report"""
        return self.performance.get_report()
    
    def print_report(self):
        """Print robot report"""
        self.performance.print_report()
    
    def get_steps_log(self):
        """Get steps log"""
        return self.steps_log
