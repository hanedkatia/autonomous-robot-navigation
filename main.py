


from src.robot_navigation.grid import Grid
from src.robot_navigation.algorithms import (
    bfs,
    dijkstra,
    calculate_path_cost
)
from src.robot_navigation.visualization import visualize_grid


def main():

    # 1. Create obstacles
    obstacles = {
        (1, 2),
        (2, 1),
        (3, 3)
    }

    # 2. Define terrain costs
    terrain_costs = {
    (0, 2): 3,
    (1, 0): 8,
    (1, 1): 8,
    (1, 3): 3,
    (2, 0): 8,
    (2, 3): 8,
    (3, 1): 3,
    (3, 2): 3
}

    # 3. Create the environment
    grid = Grid(
        rows=5,
        cols=5,
        obstacles=obstacles,
        terrain_costs=terrain_costs
    )

    # 4. Define start and goal
    start = (0, 0)
    goal = (4, 4)

    # 5. Display environment information
    print("=== AUTONOMOUS ROBOT NAVIGATION ===")
    print("Grid dimensions:", grid.rows, "x", grid.cols)
    print("Start position:", start)
    print("Goal position:", goal)
    print("Obstacles:", grid.obstacles)
    print("Terrain costs:", grid.terrain_costs)

    # 6. Run BFS
    bfs_path = bfs(grid, start, goal)

    print("\n=== BFS RESULTS ===")
    print("BFS path:", bfs_path)
    print("BFS path length:", len(bfs_path) - 1 if bfs_path else None)
    print("BFS total cost:", calculate_path_cost(grid, bfs_path))

    # 7. Run Dijkstra
    dijkstra_path = dijkstra(grid, start, goal)

    print("\n=== DIJKSTRA RESULTS ===")
    print("Dijkstra path:", dijkstra_path)
    print(
        "Dijkstra path length:",
        len(dijkstra_path) - 1 if dijkstra_path else None
    )
    print(
        "Dijkstra total cost:",
        calculate_path_cost(grid, dijkstra_path)
    )

    # 8. Visualize BFS path
    print("\nDisplaying BFS path...")
    visualize_grid(grid, start, goal, bfs_path)

    # 9. Visualize Dijkstra path
    print("Displaying Dijkstra path...")
    visualize_grid(grid, start, goal, dijkstra_path)
    print("BFS total cost:", calculate_path_cost(grid, bfs_path))
    print("Dijkstra total cost:", calculate_path_cost(grid, dijkstra_path))

if __name__ == "__main__":
    main()
