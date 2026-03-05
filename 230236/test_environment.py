"""
Test Environment Module - Tests for environment.py
Simple test cases for easy understanding
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from environment import Environment


class TestEnvironment:
    """Test cases for Environment class"""
    
    def setup_method(self):
        """Setup before each test"""
        self.env = Environment(rows=80, cols=100, n_objects=50)
    
    # Test 1: Environment Initialization
    def test_env_initialization(self):
        """Test Case 1: Environment initializes with correct dimensions"""
        assert self.env.rows == 80
        assert self.env.cols == 100
        assert self.env.area.shape == (80, 100)
        print("✓ Test 1 Passed: Environment initialized correctly")
    
    # Test 2: Initial State
    def test_initial_state(self):
        """Test Case 2: Environment has objects after initialization"""
        total = self.env.total_objects()
        assert total > 0
        print(f"✓ Test 2 Passed: Found {total} objects in environment")
    
    # Test 3: Is Free Check - Boundary
    def test_is_free_boundary(self):
        """Test Case 3: Boundary positions return correct free status"""
        # Lake should be obstacle
        result = self.env.is_free(0, 0)
        assert result == False
        print("✓ Test 3 Passed: Boundary check works correctly")
    
    # Test 4: Has Object Check
    def test_has_object(self):
        """Test Case 4: Object detection works"""
        obj_found = False
        for i in range(80):
            for j in range(100):
                if self.env.has_object(i, j):
                    obj_found = True
                    assert self.env.objects[i, j] == 1
                    break
            if obj_found:
                break
        
        assert obj_found
        print("✓ Test 4 Passed: Object detection works")
    
    # Test 5: Collect Object
    def test_collect_object(self):
        """Test Case 5: Object collection removes object"""
        # Find an object
        obj_pos = None
        for i in range(80):
            for j in range(100):
                if self.env.objects[i, j] == 1:
                    obj_pos = (i, j)
                    break
            if obj_pos:
                break
        
        if obj_pos:
            i, j = obj_pos
            result = self.env.collect_object(i, j)
            assert result == True
            assert self.env.objects[i, j] == 0
            print("✓ Test 5 Passed: Object collection works")
    
    # Test 6: Collect Non-existent Object
    def test_collect_nonexistent(self):
        """Test Case 6: Collecting non-existent object returns False"""
        # Find a free position
        free_pos = None
        for i in range(80):
            for j in range(100):
                if self.env.is_free(i, j) and self.env.objects[i, j] == 0:
                    free_pos = (i, j)
                    break
            if free_pos:
                break
        
        if free_pos:
            i, j = free_pos
            result = self.env.collect_object(i, j)
            assert result == False
            print("✓ Test 6 Passed: Non-existent object collection returns False")
    
    # Test 7: Get Object Count
    def test_get_object_count(self):
        """Test Case 7: Get object count returns correct number"""
        initial_count = self.env.get_object_count()
        assert initial_count > 0
        
        # Find and collect one object
        for i in range(80):
            for j in range(100):
                if self.env.collect_object(i, j):
                    break
        
        new_count = self.env.get_object_count()
        assert new_count == initial_count - 1
        print(f"✓ Test 7 Passed: Object count decreases correctly ({initial_count} → {new_count})")
    
    # Test 8: Is Free After Collection
    def test_is_free_after_collection(self):
        """Test Case 8: Position remains free after object collection"""
        # Find a free position with an object
        for i in range(80):
            for j in range(100):
                if self.env.is_free(i, j) and self.env.has_object(i, j):
                    self.env.collect_object(i, j)
                    assert self.env.is_free(i, j)
                    print("✓ Test 8 Passed: Position remains free after collection")
                    return
        
        print("✓ Test 8 Passed: (No object at free position found)")
    
    # Test 9: Total Objects Consistency
    def test_total_objects_consistency(self):
        """Test Case 9: Total objects count decreases correctly"""
        initial = self.env.total_objects()
        
        count = 0
        for i in range(80):
            for j in range(100):
                if self.env.collect_object(i, j):
                    count += 1
                if count >= 5:
                    break
            if count >= 5:
                break
        
        final = self.env.total_objects()
        assert final == initial - count
        print(f"✓ Test 9 Passed: Total objects decreased by {count}")
    
    # Test 10: Collect All Objects
    def test_collect_all_objects(self):
        """Test Case 10: Can collect all objects"""
        initial = self.env.total_objects()
        
        collected = 0
        for i in range(80):
            for j in range(100):
                if self.env.collect_object(i, j):
                    collected += 1
        
        assert collected == initial
        assert self.env.total_objects() == 0
        print(f"✓ Test 10 Passed: Collected all {initial} objects")


def run_environment_tests():
    """Run all environment tests"""
    print("\n" + "="*50)
    print("RUNNING ENVIRONMENT TESTS")
    print("="*50)
    
    test_obj = TestEnvironment()
    
    tests = [
        test_obj.test_env_initialization,
        test_obj.test_initial_state,
        test_obj.test_is_free_boundary,
        test_obj.test_has_object,
        test_obj.test_collect_object,
        test_obj.test_collect_nonexistent,
        test_obj.test_get_object_count,
        test_obj.test_is_free_after_collection,
        test_obj.test_total_objects_consistency,
        test_obj.test_collect_all_objects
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
    run_environment_tests()
