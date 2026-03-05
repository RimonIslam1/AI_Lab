"""
Master Test Runner - Runs all tests
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from test_environment import run_environment_tests
from test_action_perception import run_action_perception_tests
from test_performance import run_performance_tests
from test_mainrobo import run_robot_agent_tests


def main():
    """Run all tests"""
    print("\n" + "="*70)
    print(" "*15 + "ROBOT CLEANER SYSTEM - COMPLETE TEST SUITE")
    print("="*70)
    
    # Run all test modules
    run_environment_tests()
    run_action_perception_tests()
    run_performance_tests()
    run_robot_agent_tests()
    
    print("\n" + "="*70)
    print(" "*20 + "ALL TESTS COMPLETED")
    print("="*70 + "\n")


if __name__ == "__main__":
    main()
