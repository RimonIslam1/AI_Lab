import numpy as np
class Environment:
    def __init__(self):
        self.ku_campus = np.zeros((80, 100), dtype=int) #Must be at least 80x100 dimensions
    def create_human_space(self):
        self.ku_campus[20:50, 1:20] = HazzardObject.human_space

    def initial_state(self):
        self.ku_campus[1:19, 21:60] = HazzardObject.object
    def get_cell_value(self, x,y):
        return self.ku_campus[x,y]
    def set_cell_value(self, x, y, value):
        self.ku_campus[x, y] = value

class Move:
    RIGHT = (0,1)
    LEFT=(0,-1)
    UP = (-1,0)
    DOWN = (1,0)


class Transition:
    def __init__(self):
        pass
    def get_percept_history(self):
        pass
    def save_sequence(self):
        pass


class HazzardObject:
    human_space = 1
    non_human = 0
    object = 999
    clean = 0
    def __init__(self):
        pass
    def random_positions(self):
        pass
    def collected(self):
        pass