import sys
import os
import numpy as np
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)
from sys_module.robo_sys import KuRobo, Coordinate
from performance import Performance

def robo_run():
    performance = Performance()
    kurob = KuRobo(Coordinate(1, 2))
    kurob.initiate_human_space()     
    kurob.initiate_hazard_objects()
    kurob.place_obstacles(10) 
    kurob.environment.display_env()
    kurob.drive(1000, performance)
    print("\n" + "="*7)
    print("REPORT:")
    print("="*7)
    if kurob.transition.history:
        print(f"Robot Movements: {kurob.transition.history[:]}")
    print('\n')
    if kurob.object_position:
        positions = [(coord.x, coord.y) for coord in kurob.object_position]
        print(f"Object Collected Positions: {positions}")
    print('\n')
    print(f"Total objects in map: {kurob.total_objects}")
    print(f"Objects collected: {performance.objects_collected}")
    print(f"Steps taken: {performance.steps_taken}")
    print(f"Performance efficiency: {performance.calculate():.2f}%")

if __name__ == "__main__":
    robo_run()