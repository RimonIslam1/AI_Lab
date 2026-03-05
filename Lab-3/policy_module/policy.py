import random
import sys
import os

# Add the sys_module to path to import Move
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'sys_module'))
from sys_module.environment import Move

class Policy:
    def __init__(self):
        pass
    
    def getRandomMove(self):
        moves = [Move.RIGHT, Move.LEFT, Move.UP, Move.DOWN]
        return random.choice(moves)