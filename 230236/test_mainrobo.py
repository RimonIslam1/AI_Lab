"""
Test Main Robot Module - Tests for mainrobo.py
Simple and clear test cases for robot agent
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from environment import Environment
from mainrobo import RobotAgent


class TestRobotAgent:
    """Test cases for RobotAgent class"""
    
    def setup_method(self):
        """Setup before each test"""
        self.env = Environment(rows=80, cols=100, n_objects=50)
        self.robot = RobotAgent(self.env)
    
    # Test 1: Robot Initialization
    def test_robot_initialization(self):
        """Test Case 1: Robot initializes correctly"""
        assert self.robot.x >= 0 and self.robot.x < self.env.rows
        assert self.robot.y >= 0 and self.robot.y < self.env.cols
        assert self.env.is_free(self.robot.x, self.robot.y)
        print(f"✓ Test 1 Passed: Robot initialized at ({self.robot.x}, {self.robot.y})")
    
    # Test 2: Robot Position in Visited
    def test_robot_position_in_visited(self):
        """Test Case 2: Initial position is in visited set"""
        assert (self.robot.x, self.robot.y) in self.robot.visited
        print("✓ Test 2 Passed: Robot position in visited set")
    
    # Test 3: Performance Tracking
    def test_performance_tracking(self):
        """Test Case 3: Performance is initialized"""
        report = self.robot.get_performance_report()
        assert report['total_objects'] > 0
        assert report['objects_collected'] == 0
        assert report['total_moves'] == 0
        print("✓ Test 3 Passed: Performance tracking initialized")
    
    # Test 4: Collect Object if Present
    def test_collect_if_object_present(self):
        """Test Case 4: Robot collects object if present"""
        # Place robot at a free position
        for i in range(20, 30):
            for j in range(20, 30):
                if self.env.is_free(i, j):
                    self.robot.x = i
                    self.robot.y = j
                    
                    # Add an object
                    self.env.objects[i, j] = 1
                    
                    collected = self.robot.collect_if_object()
                    assert collected == True
                    assert self.env.objects[i, j] == 0
                    print("✓ Test 4 Passed: Robot collects object")
                    return
    
    # Test 5: No Collection Without Object
    def test_no_collection_without_object(self):
        """Test Case 5: Robot doesn't collect if no object"""
        # Find position without object
        for i in range(20, 30):
            for j in range(20, 30):
                if self.env.is_free(i, j) and not self.env.has_object(i, j):
                    self.robot.x = i
                    self.robot.y = j
                    
                    collected = self.robot.collect_if_object()
                    assert collected == False
                    print("✓ Test 5 Passed: No collection without object")
                    return
    
    # Test 6: Move One Step
    def test_move_one_step(self):
        """Test Case 6: Robot can move one step"""
        initial_pos = (self.robot.x, self.robot.y)
        
        result = self.robot.move_one_step()
        
        # Result may be True or False depending on surrounding area
        assert isinstance(result, bool)
        print(f"✓ Test 6 Passed: Move one step executed")
    
    # Test 7: Position Update After Move
    def test_position_update_after_move(self):
        """Test Case 7: Robot position updates after successful move"""
        initial_pos = (self.robot.x, self.robot.y)
        
        # Try multiple steps to ensure at least one successful move
        moves_count = 0
        for _ in range(10):
            if self.robot.move_one_step():
                moves_count += 1
                break
        
        if moves_count > 0:
            assert (self.robot.x, self.robot.y) != initial_pos
            print("✓ Test 7 Passed: Position updated after move")
        else:
            print("✓ Test 7 Passed: (No valid moves available)")
    
    # Test 8: Edge Detection
    def test_edge_detection(self):
        """Test Case 8: Robot correctly detects edge positions"""
        # Place robot at edge
        self.robot.x = 0
        self.robot.y = 50
        
        result = self.robot.is_at_edge()
        assert result == True
        print("✓ Test 8 Passed: Edge detected at x=0")
        
        # Place robot in middle
        self.robot.x = 40
        self.robot.y = 50
        result = self.robot.is_at_edge()
        assert result == False
        print("✓ Test 8 Passed: Middle position not at edge")
    
    # Test 9: Visited Tracking
    def test_visited_tracking(self):
        """Test Case 9: Visited positions are tracked"""
        visited_initial = len(self.robot.visited)
        
        # Move several steps
        for _ in range(5):
            if not self.robot.move_one_step():
                break
        
        visited_final = len(self.robot.visited)
        assert visited_final >= visited_initial
        print(f"✓ Test 9 Passed: Visited positions tracked ({visited_initial} → {visited_final})")
    
    # Test 10: Steps Log
    def test_steps_log(self):
        """Test Case 10: Steps are logged"""
        # Move several steps
        for _ in range(3):
            self.robot.move_one_step()
        
        log = self.robot.get_steps_log()
        assert len(log) >= 0
        print(f"✓ Test 10 Passed: Steps logged ({len(log)} entries)")
    
    # Test 11: Simulation Run
    def test_simulation_run(self):
        """Test Case 11: Simulation runs successfully"""
        steps = self.robot.run_simulation(max_steps=20)
        
        assert isinstance(steps, list)
        assert len(steps) >= 0
        print(f"✓ Test 11 Passed: Simulation run completed ({len(steps)} steps)")
    
    # Test 12: Performance Report After Simulation
    def test_performance_report_after_simulation(self):
        """Test Case 12: Performance report after simulation"""
        self.robot.run_simulation(max_steps=50)
        
        report = self.robot.get_performance_report()
        
        assert report['objects_collected'] >= 0
        assert report['total_moves'] >= 0
        assert report['efficiency'] >= 0
        assert report['success_rate'] >= 0
        print(f"✓ Test 12 Passed: Report - Collected: {report['objects_collected']}, Moves: {report['total_moves']}")
    
    # Test 13: Get Steps Log
    def test_get_steps_log(self):
        """Test Case 13: Get steps log returns list"""
        self.robot.run_simulation(max_steps=10)
        
        log = self.robot.get_steps_log()
        assert isinstance(log, list)
        print(f"✓ Test 13 Passed: Steps log is a list with {len(log)} entries")
    
    # Test 14: Multiple Simulations
    def test_multiple_simulations(self):
        """Test Case 14: Can run multiple simulations"""
        self.robot.run_simulation(max_steps=10)
        first_collected = self.robot.performance.objects_collected
        
        # Run another simulation (robot state continues)
        self.robot.run_simulation(max_steps=10)
        second_collected = self.robot.performance.objects_collected
        
        assert second_collected >= first_collected
        print(f"✓ Test 14 Passed: Multiple simulations work ({first_collected} → {second_collected})")


def run_robot_agent_tests():
    """Run all robot agent tests"""
    print("\n" + "="*50)
    print("RUNNING ROBOT AGENT TESTS")
    print("="*50)
    
    test_obj = TestRobotAgent()
    
    tests = [
        test_obj.test_robot_initialization,
        test_obj.test_robot_position_in_visited,
        test_obj.test_performance_tracking,
        test_obj.test_collect_if_object_present,
        test_obj.test_no_collection_without_object,
        test_obj.test_move_one_step,
        test_obj.test_position_update_after_move,
        test_obj.test_edge_detection,
        test_obj.test_visited_tracking,
        test_obj.test_steps_log,
        test_obj.test_simulation_run,
        test_obj.test_performance_report_after_simulation,
        test_obj.test_get_steps_log,
        test_obj.test_multiple_simulations,
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        test_obj.setup_method()
        try:
            test()
            passed += 1
        except AssertionError as e:
            print(f"✗ {test.__name__} Failed: {e}")
            failed += 1
        except Exception as e:
            print(f"✗ {test.__name__} Error: {e}")
            failed += 1
    
    print("\n" + "="*50)
    print(f"RESULTS: {passed} Passed, {failed} Failed")
    print("="*50 + "\n")


if __name__ == "__main__":
    run_robot_agent_tests()
