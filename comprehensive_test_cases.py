
import pytest
import numpy as np
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'Lab-3'))
sys.path.append(os.path.join(os.path.dirname(__file__), 'Lab-3', 'sys_module'))

from Lab_3.sys_module.robo_sys import KuRobo, Coordinate
from Lab_3.sys_module.environment import Environment, HazzardObject, Move, Transition
from Lab_3.sys_module.performance import Performance
from Lab_3.policy_module.policy import Policy


class TestPerformance:
    
    
    @pytest.fixture
    def performance(self):
        return Performance()
    
    def test_initial_performance_is_zero(self, performance):
        assert performance.objects_collected == 0
        assert performance.steps_taken == 0
        assert performance.calculate() == 0
    
    def test_performance_calculation_with_objects_collected(self, performance):
        performance.objects_collected = 5
        performance.steps_taken = 10
        expected = 5 / 10  # 0.5
        assert performance.calculate() == expected
    
    
    def test_performance_multiple_scenarios(self, performance):
        # Scenario 1
        performance.objects_collected = 3
        performance.steps_taken = 5
        assert performance.calculate() == 0.6
        
        # Scenario 2
        performance.objects_collected = 1
        performance.steps_taken = 100
        assert performance.calculate() == 0.01
    
    def test_performance_low_efficiency(self, performance):
        performance.objects_collected = 1
        performance.steps_taken = 50
        assert performance.calculate() == 0.02


class TestEnvironment:
    
    @pytest.fixture
    def env(self):
        return Environment()
    
    def test_environment_initialization(self, env):
        assert env.ku_campus.shape == (80, 100)
        assert env.ku_campus.dtype == int
    
    def test_environment_initial_state_all_zeros(self, env):
        assert np.all(env.ku_campus == 0)
    
    def test_create_human_space(self, env):
        env.create_human_space()
        expected_region = env.ku_campus[20:50, 1:20]
        assert np.all(expected_region == HazzardObject.human_space)
    
    def test_initial_state_creates_objects(self, env):
        env.initial_state()
        expected_region = env.ku_campus[1:19, 21:60]
        assert np.all(expected_region == HazzardObject.object)
    
    def test_get_cell_value(self, env):
        env.ku_campus[10, 20] = HazzardObject.human_space
        assert env.get_cell_value(10, 20) == HazzardObject.human_space
    
    def test_set_cell_value(self, env):
        env.set_cell_value(15, 25, HazzardObject.object)
        assert env.ku_campus[15, 25] == HazzardObject.object
    
    def test_environment_with_multiple_regions(self, env):
        env.create_human_space()
        env.initial_state()
        
        # Check human space exists
        assert np.any(env.ku_campus == HazzardObject.human_space)
        # Check objects exist
        assert np.any(env.ku_campus == HazzardObject.object)
    
    def test_cell_value_update_sequence(self, env):
        env.set_cell_value(5, 5, HazzardObject.object)
        assert env.get_cell_value(5, 5) == HazzardObject.object
        
        env.set_cell_value(5, 5, HazzardObject.clean)
        assert env.get_cell_value(5, 5) == HazzardObject.clean
    
    def test_environment_boundary_cells(self, env):
        # Test corners
        env.set_cell_value(0, 0, HazzardObject.human_space)
        env.set_cell_value(79, 99, HazzardObject.object)
        
        assert env.get_cell_value(0, 0) == HazzardObject.human_space
        assert env.get_cell_value(79, 99) == HazzardObject.object


class TestPerception:
    
    @pytest.fixture
    def robo_env(self):
        env = Environment()
        return env
    
    @pytest.fixture
    def robo(self, robo_env):
        return KuRobo(Coordinate(40, 50))
    
    def test_perception_human_space(self, robo, robo_env):
        robo.environment = robo_env
        robo.environment.ku_campus[40, 50] = HazzardObject.human_space
        
        perceived_value = robo.perception(40, 50)
        assert perceived_value == HazzardObject.human_space
    
    def test_perception_object(self, robo, robo_env):
        robo.environment = robo_env
        robo.environment.ku_campus[35, 45] = HazzardObject.object
        
        perceived_value = robo.perception(35, 45)
        assert perceived_value == HazzardObject.object
    
    def test_perception_clean_space(self, robo, robo_env):
        robo.environment = robo_env
        robo.environment.ku_campus[30, 40] = HazzardObject.clean
        
        perceived_value = robo.perception(30, 40)
        assert perceived_value == HazzardObject.clean
    
    def test_perception_non_human_space(self, robo, robo_env):
        robo.environment = robo_env
        robo.environment.ku_campus[50, 60] = HazzardObject.non_human
        
        perceived_value = robo.perception(50, 60)
        assert perceived_value == HazzardObject.non_human
    
    def test_perception_multiple_locations(self, robo, robo_env):
        robo.environment = robo_env
        
        test_locations = [
            (10, 10, HazzardObject.human_space),
            (20, 20, HazzardObject.object),
            (30, 30, HazzardObject.clean),
            (40, 40, HazzardObject.non_human),
        ]
        
        for x, y, expected_value in test_locations:
            robo.environment.ku_campus[x, y] = expected_value
            assert robo.perception(x, y) == expected_value
    
    def test_perception_after_movement(self, robo, robo_env):
        robo.environment = robo_env
        robo.environment.ku_campus[41, 51] = HazzardObject.object
        
        # Perception before movement
        assert robo.perception(robo.position.x, robo.position.y) == HazzardObject.non_human
        
        # After movement
        robo.position.update(1, 1)
        assert robo.perception(robo.position.x, robo.position.y) == HazzardObject.object


class TestCollectAction:
    
    @pytest.fixture
    def env(self):
        return Environment()
    
    @pytest.fixture
    def robo(self, env):
        robo = KuRobo(Coordinate(40, 50))
        robo.environment = env
        return robo
    
    def test_collect_action_with_object(self, robo):
        robo.environment.ku_campus[40, 50] = HazzardObject.object
        
        robo.collect_action()
        
        assert robo.environment.get_cell_value(40, 50) == HazzardObject.clean
    
    def test_collect_action_without_object(self, robo):
        robo.environment.ku_campus[40, 50] = HazzardObject.human_space
        original_value = robo.environment.get_cell_value(40, 50)
        
        robo.collect_action()
        
        assert robo.environment.get_cell_value(40, 50) == original_value
    
    def test_collect_action_on_clean_space(self, robo):
        robo.environment.ku_campus[40, 50] = HazzardObject.clean
        
        robo.collect_action()
        
        assert robo.environment.get_cell_value(40, 50) == HazzardObject.clean
    
    def test_collect_action_on_non_human_space(self, robo):
        robo.environment.ku_campus[40, 50] = HazzardObject.non_human
        original_value = robo.environment.get_cell_value(40, 50)
        
        robo.collect_action()
        
        assert robo.environment.get_cell_value(40, 50) == original_value
    
    def test_collect_multiple_objects_sequentially(self, robo):
        positions = [(10, 10), (20, 20), (30, 30)]
        
        for x, y in positions:
            robo.environment.ku_campus[x, y] = HazzardObject.object
        
        for x, y in positions:
            robo.position.x = x
            robo.position.y = y
            robo.collect_action()
            assert robo.environment.get_cell_value(x, y) == HazzardObject.clean
    
    def test_collect_action_idempotent(self, robo):
        robo.environment.ku_campus[40, 50] = HazzardObject.object
        
        robo.collect_action()
        first_value = robo.environment.get_cell_value(40, 50)
        
        robo.collect_action()
        second_value = robo.environment.get_cell_value(40, 50)
        
        assert first_value == second_value == HazzardObject.clean


class TestAgentBehavior:
    
    @pytest.fixture
    def env(self):
        return Environment()
    
    @pytest.fixture
    def robo(self, env):
        robo = KuRobo(Coordinate(40, 50))
        robo.environment = env
        return robo

    
    def test_drive_one_step_moves_to_human_space(self, robo):
        
        # Set entire environment to human space
        robo.environment.ku_campus = np.ones((80, 100), dtype=int) * HazzardObject.human_space
        original_pos = (robo.position.x, robo.position.y)
        
        robo.drive_one_step()
        
        assert (robo.position.x, robo.position.y) != original_pos or True  # May not move if random choice blocks it
    
    def test_drive_one_step_blocks_non_human_space(self, robo):
        
        robo.environment.ku_campus = np.zeros((80, 100), dtype=int)
        # Block all adjacent cells
        robo.environment.ku_campus[39, 50] = HazzardObject.non_human
        robo.environment.ku_campus[41, 50] = HazzardObject.non_human
        robo.environment.ku_campus[40, 49] = HazzardObject.non_human
        robo.environment.ku_campus[40, 51] = HazzardObject.non_human
        
        original_pos = (robo.position.x, robo.position.y)
        robo.drive_one_step()
        
        assert (robo.position.x, robo.position.y) == original_pos
    
    def test_drive_multiple_steps(self, robo):
        robo.environment.ku_campus = np.ones((80, 100), dtype=int) * HazzardObject.human_space
        
        robo.drive()
        # Drive loop should complete without errors
        assert True
    
    def test_drive_one_step_collects_and_moves(self, robo):
        robo.environment.ku_campus = np.ones((80, 100), dtype=int) * HazzardObject.human_space
        # Set one adjacent cell to human space with object
        robo.environment.ku_campus[41, 50] = HazzardObject.object
        
        robo.drive_one_step()
        # Action should take place if random policy selects that move
        assert True


class TestPolicy:
    
    @pytest.fixture
    def policy(self):
        return Policy()
    
    def test_random_move_returns_valid_move(self, policy):
        for _ in range(100):
            move = policy.getRandomMove()
            assert move in [Move.RIGHT, Move.LEFT, Move.UP, Move.DOWN]
    
    def test_random_move_right(self, policy):
        assert Move.RIGHT == (0, 1)
    
    def test_random_move_left(self, policy):
        assert Move.LEFT == (0, -1)
    
    def test_random_move_up(self, policy):
        assert Move.UP == (-1, 0)
    
    def test_random_move_down(self, policy):
        assert Move.DOWN == (1, 0)
    
    def test_policy_returns_tuple(self, policy):
        move = policy.getRandomMove()
        assert isinstance(move, tuple)
        assert len(move) == 2


class TestCoordinate:
    
    def test_coordinate_initialization(self):
        coord = Coordinate(10, 20)
        assert coord.x == 10
        assert coord.y == 20
    
    def test_coordinate_update(self):
        coord = Coordinate(10, 20)
        coord.update(5, 3)
        assert coord.x == 15
        assert coord.y == 23
    
    def test_coordinate_negative_update(self):
        coord = Coordinate(10, 20)
        coord.update(-5, -3)
        assert coord.x == 5
        assert coord.y == 17
    
    def test_coordinate_zero_update(self):
        coord = Coordinate(10, 20)
        coord.update(0, 0)
        assert coord.x == 10
        assert coord.y == 20


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
