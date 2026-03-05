"""
Main Entry Point - Uses modular design
"""

from environment import Environment
from mainrobo import RobotAgent


def main():
    """Main function to run robot simulation"""
    # Create environment
    env = Environment(rows=80, cols=100, n_objects=50)
    
    # Create robot agent
    robot = RobotAgent(env)
    
    # Run simulation for 100 steps
    steps = robot.run_simulation(max_steps=100)
    
    # Print results
    print("\n=== ROBOT SIMULATION STARTED ===")
    print(f"Initial Objects: {env.total_objects()}")
    
    print("\n=== ROBOT MOVEMENT LOG ===")
    for step in steps:
        print(step)
    
    # Print performance report
    robot.print_report()


if __name__ == "__main__":
    main()

