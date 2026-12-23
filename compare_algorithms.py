from time import perf_counter

from src.robot_navigation.grid import Grid
from src.robot_navigation.algorithms import (
    bfs,
    dijkstra,
    a_star,
    calculate_path_cost
)
from src.robot_navigation.simulation import RobotSimulation


algorithms = {
    "BFS": bfs,
    "Dijkstra": dijkstra,
    "A*": a_star
}
for name, algorithm in algorithms.items():

    grid = Grid(
        rows=5,
        cols=5,
        obstacles={(1, 2), (2, 1), (3, 3)}
    )

    robot = RobotSimulation(
        grid=grid,
        start=(0, 0),
        goal=(4, 4),
        algorithm=algorithm,
        dynamic_obstacles={2: (0, 3)}
    )

    start_time = perf_counter()

    robot.run()

    execution_time = perf_counter() - start_time

    cost = calculate_path_cost(grid, robot.history)

    print(f"\n========== {name} ==========")
    print(f"Goal reached: {robot.success}")
    print(f"Moves: {len(robot.history) - 1}")
    print(f"Path cost: {cost}")
    print(f"Explored nodes: {robot.total_explored}")
    print(f"Recalculations: {robot.recalculations}")
    print(f"Execution time: {execution_time:.6f} s")