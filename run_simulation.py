from src.robot_navigation.grid import Grid
from src.robot_navigation.algorithms import a_star
from src.robot_navigation.simulation import RobotSimulation
from src.robot_navigation.visualization import animate_simulation


def main():

    grid = Grid(
        rows=5,
        cols=5,
        obstacles={(1, 2), (2, 1), (3, 3)}
    )

    start = (0, 0)
    goal = (4, 4)

    robot = RobotSimulation(
        grid=grid,
        start=start,
        goal=goal,
        algorithm=a_star,
        dynamic_obstacles={2: (0, 3)}
    )

    animate_simulation(grid, robot)

    print("\n========== SIMULATION RESULTS ==========")
    print(f"Goal reached: {robot.success}")
    print(f"Final position: {robot.position}")
    print(f"Number of moves: {len(robot.history) - 1}")
    print(f"Trajectory: {robot.history}")


if __name__ == "__main__":
    main()