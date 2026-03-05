from environment import Environment, HazzardObject, Transition, Move
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from policy_module.policy import Policy

class Coordinate:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def update(self, dx, dy):
        self.x += dx
        self.y += dy

class KuRobo:
    def __init__(self, coordinate):
        self.environment = Environment()
        self.position = coordinate
        self.object = HazzardObject()
        self.transition = Transition()
        self.policy = Policy()
        # Import Performance here to avoid circular imports
        from performance import Performance
        self.performance = Performance()

    def initiate_hazard_object_position(self):
        pass
    
    def drive(self):
        steps = 0
        while steps < 100:
            self.drive_one_step()
            steps += 1

    def drive_one_step(self):
        next_action = False
        dx, dy = self.policy.getRandomMove()
        # need to check whether it is a human space
        # Also need to check whether already explored the position
        if (HazzardObject.human_space == self.perception(self.position.x + dx, self.position.y + dy)):
            self.update_position(dx, dy)
            next_action = True
        if next_action:
            self.collect_action()

    def collect_action(self):
        if self.perception(self.position.x, self.position.y) == HazzardObject.object:
            self.environment.set_cell_value(self.position.x, self.position.y, HazzardObject.clean)
            # You need to save this position
    
    def perception(self, x, y):
        return self.environment.get_cell_value(x, y)
    
    def update_position(self, dx, dy):
        self.position.update(dx, dy)