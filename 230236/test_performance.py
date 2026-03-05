"""
Test Performance Module - Tests for performance.py
Simple and clear test cases
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from performance import Performance


class TestPerformance:
    """Test cases for Performance class"""
    
    def setup_method(self):
        """Setup before each test"""
        self.perf = Performance()
    
    # Test 1: Initial Performance
    def test_initial_performance(self):
        """Test Case 1: Performance initializes to zero"""
        assert self.perf.objects_collected == 0
        assert self.perf.total_moves == 0
        assert self.perf.total_objects == 0
        print("✓ Test 1 Passed: Performance initialized to zero")
    
    # Test 2: Set Total Objects
    def test_set_total_objects(self):
        """Test Case 2: Total objects can be set"""
        self.perf.set_total_objects(50)
        assert self.perf.total_objects == 50
        print("✓ Test 2 Passed: Total objects set correctly")
    
    # Test 3: Add Collected
    def test_add_collected(self):
        """Test Case 3: Collected count increases"""
        self.perf.add_collected()
        assert self.perf.objects_collected == 1
        
        self.perf.add_collected()
        assert self.perf.objects_collected == 2
        print("✓ Test 3 Passed: Collected count increases")
    
    # Test 4: Add Move
    def test_add_move(self):
        """Test Case 4: Move count increases"""
        self.perf.add_move()
        assert self.perf.total_moves == 1
        
        self.perf.add_move()
        assert self.perf.total_moves == 2
        print("✓ Test 4 Passed: Move count increases")
    
    # Test 5: Calculate Efficiency - Zero Moves
    def test_calculate_efficiency_zero_moves(self):
        """Test Case 5: Efficiency is 0 with zero moves"""
        self.perf.set_total_objects(50)
        self.perf.add_collected()
        
        efficiency = self.perf.calculate_efficiency()
        assert efficiency == 0.0
        print("✓ Test 5 Passed: Efficiency is 0 with zero moves")
    
    # Test 6: Calculate Efficiency - Normal Case
    def test_calculate_efficiency_normal(self):
        """Test Case 6: Efficiency calculated correctly"""
        self.perf.set_total_objects(50)
        
        # Add 20 collected and 50 moves
        for _ in range(20):
            self.perf.add_collected()
        
        for _ in range(50):
            self.perf.add_move()
        
        efficiency = self.perf.calculate_efficiency()
        expected = (20 / 50) * 100
        assert efficiency == round(expected, 2)
        print(f"✓ Test 6 Passed: Efficiency = {efficiency}%")
    
    # Test 7: Calculate Success Rate - Zero Objects
    def test_calculate_success_rate_zero_objects(self):
        """Test Case 7: Success rate is 0 with zero objects"""
        self.perf.set_total_objects(0)
        self.perf.add_collected()
        
        success = self.perf.calculate_success_rate()
        assert success == 0.0
        print("✓ Test 7 Passed: Success rate is 0 with zero objects")
    
    # Test 8: Calculate Success Rate - Normal Case
    def test_calculate_success_rate_normal(self):
        """Test Case 8: Success rate calculated correctly"""
        self.perf.set_total_objects(50)
        
        # Collect 30 objects
        for _ in range(30):
            self.perf.add_collected()
        
        success = self.perf.calculate_success_rate()
        expected = (30 / 50) * 100
        assert success == round(expected, 2)
        print(f"✓ Test 8 Passed: Success rate = {success}%")
    
    # Test 9: Get Report Dictionary
    def test_get_report(self):
        """Test Case 9: Report contains all required fields"""
        self.perf.set_total_objects(50)
        for _ in range(20):
            self.perf.add_collected()
        for _ in range(40):
            self.perf.add_move()
        
        report = self.perf.get_report()
        
        assert 'objects_collected' in report
        assert 'total_objects' in report
        assert 'total_moves' in report
        assert 'efficiency' in report
        assert 'success_rate' in report
        
        assert report['objects_collected'] == 20
        assert report['total_objects'] == 50
        assert report['total_moves'] == 40
        print("✓ Test 9 Passed: Report contains all fields")
    
    # Test 10: Perfect Score
    def test_perfect_score(self):
        """Test Case 10: 100% efficiency and success rate"""
        self.perf.set_total_objects(50)
        
        # Collect 50 objects in 50 moves
        for _ in range(50):
            self.perf.add_collected()
            self.perf.add_move()
        
        efficiency = self.perf.calculate_efficiency()
        success = self.perf.calculate_success_rate()
        
        assert efficiency == 100.0
        assert success == 100.0
        print("✓ Test 10 Passed: Perfect score achieved")
    
    # Test 11: Low Score
    def test_low_score(self):
        """Test Case 11: Very low efficiency and success rate"""
        self.perf.set_total_objects(100)
        
        # Collect 1 object in 100 moves
        self.perf.add_collected()
        for _ in range(100):
            self.perf.add_move()
        
        efficiency = self.perf.calculate_efficiency()
        success = self.perf.calculate_success_rate()
        
        assert efficiency == 1.0
        assert success == 1.0
        print(f"✓ Test 11 Passed: Low score - Efficiency={efficiency}%, Success={success}%")
    
    # Test 12: Multiple Operations
    def test_multiple_operations(self):
        """Test Case 12: Multiple operations update correctly"""
        self.perf.set_total_objects(20)
        
        # Simulate 5 collections and 15 moves
        for i in range(5):
            self.perf.add_collected()
        
        for i in range(15):
            self.perf.add_move()
        
        assert self.perf.objects_collected == 5
        assert self.perf.total_moves == 15
        assert self.perf.total_objects == 20
        
        print("✓ Test 12 Passed: Multiple operations work correctly")


def run_performance_tests():
    """Run all performance tests"""
    print("\n" + "="*50)
    print("RUNNING PERFORMANCE TESTS")
    print("="*50)
    
    test_obj = TestPerformance()
    
    tests = [
        test_obj.test_initial_performance,
        test_obj.test_set_total_objects,
        test_obj.test_add_collected,
        test_obj.test_add_move,
        test_obj.test_calculate_efficiency_zero_moves,
        test_obj.test_calculate_efficiency_normal,
        test_obj.test_calculate_success_rate_zero_objects,
        test_obj.test_calculate_success_rate_normal,
        test_obj.test_get_report,
        test_obj.test_perfect_score,
        test_obj.test_low_score,
        test_obj.test_multiple_operations,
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
    run_performance_tests()
