"""
Action and Perception Module - Handles robot perception and actions
Simple and clean implementation
"""

import random


class Perception:
    """Handles robot perception of the environment"""
    
    def __init__(self, environment):
        """Initialize perception with environment reference"""
        self.environment = environment
    
    def sense_position(self, x, y):
        """Sense what is at a position"""
        if self.environment.is_free(x, y):
            return "FREE"
        else:
            return "BLOCKED"
    
    def sense_object(self, x, y):
        """Check if there is an object at position"""
        if self.environment.has_object(x, y):
            return True
        return False
    
    def get_valid_moves(self, current_x, current_y, visited):
        """Get valid moves from current position"""
        moves = [
            (-1, 0, "UP"),
            (1, 0, "DOWN"),
            (0, -1, "LEFT"),
            (0, 1, "RIGHT")
        ]
        
        valid = []
        for dx, dy, direction in moves:
            nx = current_x + dx
            ny = current_y + dy
            
            if self.environment.is_free(nx, ny) and (nx, ny) not in visited:
                valid.append((nx, ny, direction))
        
        return valid


class Action:
    """Handles robot actions in the environment"""
    
    def __init__(self, environment):
        """Initialize action with environment reference"""
        self.environment = environment
    
    def collect(self, x, y):
        """Collect object at position"""
        return self.environment.collect_object(x, y)
    
    def move(self, current_x, current_y, next_x, next_y):
        """Move robot from current to next position"""
        if self.environment.is_free(next_x, next_y):
            return True, (next_x, next_y)
        return False, (current_x, current_y)
    
    def choose_move(self, valid_moves):
        """Choose a random move from valid moves"""
        if not valid_moves:
            return None
        return random.choice(valid_moves)


class RobotBrain:
    """Combines perception and action for robot decision making"""
    
    def __init__(self, environment):
        """Initialize robot brain with perception and action modules"""
        self.perception = Perception(environment)
        self.action = Action(environment)
        self.environment = environment
    
    def process_environment(self, x, y, visited):
        """Process environment and decide action"""
        # Check if there is an object here
        has_obj = self.perception.sense_object(x, y)
        
        # Get valid moves
        valid_moves = self.perception.get_valid_moves(x, y, visited)
        
        # Choose next move
        next_move = self.action.choose_move(valid_moves)
        
        return {
            'has_object': has_obj,
            'valid_moves': valid_moves,
            'next_move': next_move
        }
