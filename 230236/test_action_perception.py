"""
Test Action and Perception Module - Tests for action_perception.py
Simple and easy to understand test cases
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from environment import Environment
from action_perception import Perception, Action, RobotBrain


class TestPerception:
    """Test cases for Perception class"""
    
    def setup_method(self):
        """Setup before each test"""
        self.env = Environment(rows=80, cols=100, n_objects=50)
        self.perception = Perception(self.env)
    
    # Test 1: Sense Free Position
    def test_sense_free_position(self):
        """Test Case 1: Perception detects free positions"""
        # Find a free position
        for i in range(20, 30):
            for j in range(20, 30):
                if self.env.is_free(i, j):
                    result = self.perception.sense_position(i, j)
                    assert result == "FREE"
                    print("✓ Test 1 Passed: Perception detects free position")
                    return
    
    # Test 2: Sense Blocked Position
    def test_sense_blocked_position(self):
        """Test Case 2: Perception detects blocked positions"""
        result = self.perception.sense_position(0, 0)
        assert result == "BLOCKED"
        print("✓ Test 2 Passed: Perception detects blocked position")
    
    # Test 3: Sense Object
    def test_sense_object(self):
        """Test Case 3: Perception detects objects"""
        # Find an object
        for i in range(80):
            for j in range(100):
                if self.env.has_object(i, j):
                    result = self.perception.sense_object(i, j)
                    assert result == True
                    print("✓ Test 3 Passed: Perception detects object")
                    return
    
    # Test 4: No Object at Position
    def test_no_object_at_position(self):
        """Test Case 4: Perception correctly identifies no object"""
        # Find a free position without object
        for i in range(20, 30):
            for j in range(20, 30):
                if self.env.is_free(i, j) and not self.env.has_object(i, j):
                    result = self.perception.sense_object(i, j)
                    assert result == False
                    print("✓ Test 4 Passed: Perception identifies no object")
                    return
    
    # Test 5: Get Valid Moves
    def test_get_valid_moves(self):
        """Test Case 5: Get valid moves from a position"""
        # Find a free position in middle
        visited = set()
        
        for i in range(40, 50):
            for j in range(40, 50):
                if self.env.is_free(i, j):
                    moves = self.perception.get_valid_moves(i, j, visited)
                    assert isinstance(moves, list)
                    assert len(moves) >= 0
                    print(f"✓ Test 5 Passed: Found {len(moves)} valid moves")
                    return
    
    # Test 6: Valid Moves Have Correct Format
    def test_valid_moves_format(self):
        """Test Case 6: Valid moves have correct format (x, y, direction)"""
        visited = set()
        
        for i in range(40, 50):
            for j in range(40, 50):
                if self.env.is_free(i, j):
                    moves = self.perception.get_valid_moves(i, j, visited)
                    
                    for move in moves:
                        assert len(move) == 3
                        x, y, direction = move
                        assert isinstance(direction, str)
                        assert direction in ["UP", "DOWN", "LEFT", "RIGHT"]
                    
                    print("✓ Test 6 Passed: Valid moves have correct format")
                    return


class TestAction:
    """Test cases for Action class"""
    
    def setup_method(self):
        """Setup before each test"""
        self.env = Environment(rows=80, cols=100, n_objects=50)
        self.action = Action(self.env)
    
    # Test 1: Collect Object
    def test_collect_object(self):
        """Test Case 1: Action collects object"""
        # Find an object
        for i in range(80):
            for j in range(100):
                if self.env.has_object(i, j):
                    result = self.action.collect(i, j)
                    assert result == True
                    assert not self.env.has_object(i, j)
                    print("✓ Test 1 Passed: Action collects object")
                    return
    
    # Test 2: Collect Non-existent Object
    def test_collect_nonexistent(self):
        """Test Case 2: Collecting non-existent object fails gracefully"""
        # Find a free position
        for i in range(20, 30):
            for j in range(20, 30):
                if self.env.is_free(i, j):
                    result = self.action.collect(i, j)
                    assert result == False
                    print("✓ Test 2 Passed: Non-existent collection returns False")
                    return
    
    # Test 3: Move Success
    def test_move_success(self):
        """Test Case 3: Action moves robot successfully"""
        current_x, current_y = 40, 40
        
        # Find a free adjacent position
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            next_x = current_x + dx
            next_y = current_y + dy
            
            if self.env.is_free(next_x, next_y):
                success, new_pos = self.action.move(current_x, current_y, next_x, next_y)
                assert success == True
                assert new_pos == (next_x, next_y)
                print("✓ Test 3 Passed: Robot moves successfully")
                return
    
    # Test 4: Move to Blocked Position
    def test_move_blocked(self):
        """Test Case 4: Robot cannot move to blocked position"""
        success, new_pos = self.action.move(40, 40, 0, 0)
        assert success == False
        assert new_pos == (40, 40)
        print("✓ Test 4 Passed: Movement to blocked position fails")
    
    # Test 5: Choose Valid Move
    def test_choose_move(self):
        """Test Case 5: Choose move from valid moves"""
        valid_moves = [(40, 41, "RIGHT"), (39, 40, "UP")]
        
        # Test multiple times due to randomness
        chosen_moves = set()
        for _ in range(20):
            move = self.action.choose_move(valid_moves)
            if move:
                chosen_moves.add(move)
        
        assert len(chosen_moves) > 0
        print("✓ Test 5 Passed: Move selection works")
    
    # Test 6: Choose from Empty Moves
    def test_choose_from_empty(self):
        """Test Case 6: Return None when no valid moves"""
        result = self.action.choose_move([])
        assert result is None
        print("✓ Test 6 Passed: Returns None for empty moves")


class TestRobotBrain:
    """Test cases for RobotBrain class"""
    
    def setup_method(self):
        """Setup before each test"""
        self.env = Environment(rows=80, cols=100, n_objects=50)
        self.brain = RobotBrain(self.env)
    
    # Test 1: Process Environment
    def test_process_environment(self):
        """Test Case 1: Robot brain processes environment"""
        visited = set()
        
        for i in range(40, 50):
            for j in range(40, 50):
                if self.env.is_free(i, j):
                    decision = self.brain.process_environment(i, j, visited)
                    
                    assert 'has_object' in decision
                    assert 'valid_moves' in decision
                    assert 'next_move' in decision
                    
                    print("✓ Test 1 Passed: Brain processes environment correctly")
                    return
    
    # Test 2: Decision Includes Object Detection
    def test_decision_object_detection(self):
        """Test Case 2: Decision includes object detection"""
        visited = set()
        
        # Find position with object
        for i in range(80):
            for j in range(100):
                if self.env.is_free(i, j) and self.env.has_object(i, j):
                    decision = self.brain.process_environment(i, j, visited)
                    assert decision['has_object'] == True
                    print("✓ Test 2 Passed: Brain detects object in decision")
                    return
    
    # Test 3: Decision Includes Valid Moves
    def test_decision_valid_moves(self):
        """Test Case 3: Decision includes valid moves"""
        visited = set()
        
        for i in range(40, 50):
            for j in range(40, 50):
                if self.env.is_free(i, j):
                    decision = self.brain.process_environment(i, j, visited)
                    assert isinstance(decision['valid_moves'], list)
                    print("✓ Test 3 Passed: Decision includes valid moves")
                    return


def run_action_perception_tests():
    """Run all action and perception tests"""
    print("\n" + "="*50)
    print("RUNNING ACTION & PERCEPTION TESTS")
    print("="*50)
    
    all_tests = []
    
    # Perception tests
    test_perception = TestPerception()
    all_tests.extend([
        (test_perception.setup_method, test_perception.test_sense_free_position),
        (test_perception.setup_method, test_perception.test_sense_blocked_position),
        (test_perception.setup_method, test_perception.test_sense_object),
        (test_perception.setup_method, test_perception.test_no_object_at_position),
        (test_perception.setup_method, test_perception.test_get_valid_moves),
        (test_perception.setup_method, test_perception.test_valid_moves_format),
    ])
    
    # Action tests
    test_action = TestAction()
    all_tests.extend([
        (test_action.setup_method, test_action.test_collect_object),
        (test_action.setup_method, test_action.test_collect_nonexistent),
        (test_action.setup_method, test_action.test_move_success),
        (test_action.setup_method, test_action.test_move_blocked),
        (test_action.setup_method, test_action.test_choose_move),
        (test_action.setup_method, test_action.test_choose_from_empty),
    ])
    
    # RobotBrain tests
    test_brain = TestRobotBrain()
    all_tests.extend([
        (test_brain.setup_method, test_brain.test_process_environment),
        (test_brain.setup_method, test_brain.test_decision_object_detection),
        (test_brain.setup_method, test_brain.test_decision_valid_moves),
    ])
    
    passed = 0
    failed = 0
    
    for setup, test in all_tests:
        try:
            setup()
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
    run_action_perception_tests()
