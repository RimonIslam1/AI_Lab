from sys_module.robo_sys import KuRobo, Coordinate
from sys_module.performance import Performance

def main():
    robo = KuRobo(Coordinate(0, 0))
    robo.environment.create_human_space()
    robo.environment.initial_state()
    robo.drive()

if __name__ == "__main__":
    main()