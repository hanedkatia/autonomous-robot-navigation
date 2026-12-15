

import random
import time

from src.robot_navigation.grid import Grid
from src.robot_navigation.algorithms import (
    bfs, dijkstra, a_star, calculate_path_cost
)


def generate_scenario(size, seed):
    rng = random.Random(seed)

    for attempt in range(1000):
        obstacles = set()
        terrain_costs = {}

        start = (0, 0)
        goal = (size - 1, size - 1)

        # Generate random obstacles
        for row in range(size):
            for col in range(size):
                position = (row, col)

                if position not in (start, goal):
                    if rng.random() < 0.20:
                        obstacles.add(position)

        # Generate different terrain costs
        for row in range(size):
            for col in range(size):
                position = (row, col)

                if position not in obstacles and position != start:
                    if rng.random() < 0.15:
                        terrain_costs[position] = rng.randint(3, 8)

        grid = Grid(
            rows=size,
            cols=size,
            obstacles=obstacles,
            terrain_costs=terrain_costs
        )

        path, _ = bfs(grid, start, goal)

        # Keep only scenarios where a path exists
        if path is not None:
            return grid, start, goal

    raise RuntimeError("Could not generate a connected grid.")


def benchmark():

    sizes = [5, 10, 20, 30, 50]
    repetitions = 10

    print("\n========== RANDOM GRID BENCHMARK ==========")
    print(
        f"{'Size':<10} {'Algorithm':<12} "
        f"{'Cost':<10} {'Nodes':<10} {'Time (ms)':<12}"
    )
    print("-" * 60)

    for size in sizes:

        grid, start, goal = generate_scenario(size, seed=42 + size)

        algorithms = [
            ("BFS", bfs),
            ("Dijkstra", dijkstra),
            ("A*", a_star)
        ]

        results = {}

        for name, algorithm in algorithms:

            total_time = 0

            for _ in range(repetitions):
                start_time = time.perf_counter()
                path, explored = algorithm(grid, start, goal)
                total_time += time.perf_counter() - start_time

            average_time = (total_time / repetitions) * 1000
            cost = calculate_path_cost(grid, path)

            results[name] = cost

            print(
                f"{size}x{size:<7} "
                f"{name:<12} "
                f"{cost:<10} "
                f"{explored:<10} "
                f"{average_time:.3f}"
            )

        # Dijkstra and A* should find the same optimal cost
        assert results["Dijkstra"] == results["A*"], (
            f"Optimality check failed for size {size}"
        )

        print("Optimality check: PASSED\n")


if __name__ == "__main__":
    benchmark()
