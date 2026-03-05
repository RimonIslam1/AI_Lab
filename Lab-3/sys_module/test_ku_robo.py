import pytest
import numpy as np
import sys
import os
sys.path.append(os.path.dirname(__file__))
from robo_sys import KuRobo, Coordinate
from environment import Environment, HazzardObject

class TestKuRobo:
    @pytest.fixture
    def env(self):
        return Environment()
    
    def test_drive_one_step_moves_to_human_space(self, env): # Test that agent moves when target is human space
        env.ku_campus = np.ones((80, 100), dtype=int) # made the whole environment human space
        robo = KuRobo(Coordinate(4, 4))
        robo.environment = env
        robo.drive_one_step()
        print(robo.position)
        assert (robo.position.x, robo.position.y) != (4, 4)
    
    def test_drive_one_step_blocks_non_human_space(self, env): # Test that agent doesn't move when target is non-human space
        env.ku_campus = np.zeros((80, 100), dtype=int)
        env.ku_campus[5, 4] = HazzardObject.non_human
        env.ku_campus[4, 5] = HazzardObject.non_human
        env.ku_campus[3, 4] = HazzardObject.non_human
        env.ku_campus[4, 3] = HazzardObject.non_human
        robo = KuRobo(Coordinate(4, 4))
        robo.environment = env
        original_position = (robo.position.x, robo.position.y)
        robo.drive_one_step()
        assert (robo.position.x, robo.position.y) == original_position 
    
    def test_drive_one_step_moves_and_collects_object(self, env): # Test that agent moves to object position and collects it
        env.ku_campus = np.zeros((80, 100), dtype=int)
        env.ku_campus[5, 4] = HazzardObject.object
        env.ku_campus[4, 5] = HazzardObject.object
        env.ku_campus[3, 4] = HazzardObject.object
        env.ku_campus[4, 3] = HazzardObject.object
        robo = KuRobo(Coordinate(4, 4))
        robo.environment = env
        robo.drive_one_step()
        assert env.get_cell_value(robo.position.x, robo.position.y) == HazzardObject.clean
    
    def test_collect_action_does_nothing_on_non_object(self, env): # Test that collect_action does nothing when no object present
        env.ku_campus = np.zeros((80, 100), dtype=int)
        env.ku_campus[4, 4] = HazzardObject.human_space
        robo = KuRobo(Coordinate(4, 4))
        robo.environment = env
        original_value = env.get_cell_value(4, 4)
        robo.collect_action()
        assert env.get_cell_value(4, 4) == original_value

    if __name__ == "__main__":
        pytest.main([__file__,"-v"])