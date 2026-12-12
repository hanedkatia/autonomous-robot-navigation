


from src.robot_navigation.grid import Grid
from src.robot_navigation.algorithms import (
    bfs, dijkstra, a_star, calculate_path_cost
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
    bfs_path, bfs_explored = bfs(grid, start, goal)

    print("\n=== BFS RESULTS ===")
    print("BFS path:", bfs_path)
    print("BFS path length:", len(bfs_path) - 1 if bfs_path else None)
    print("BFS total cost:", calculate_path_cost(grid, bfs_path))
    print("BFS explored nodes:", bfs_explored)

    # 7. Run Dijkstra
    dijkstra_path, dijkstra_explored = dijkstra(grid, start, goal)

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
    print("Dijkstra explored nodes:", dijkstra_explored)

    # 8. Run A*
    a_star_path, a_star_explored = a_star(grid, start, goal)

    print("\n=== A* RESULTS ===")
    print("A* path:", a_star_path)
    print(
        "A* path length:",
        len(a_star_path) - 1 if a_star_path else None
    )
    print(
        "A* total cost:",
        calculate_path_cost(grid, a_star_path)
    )
    print("A* explored nodes:", a_star_explored)

    # 9. Visualize BFS path
    print("\nDisplaying BFS path...")
    visualize_grid(grid, start, goal, bfs_path)

    # 10. Visualize Dijkstra path
    print("Displaying Dijkstra path...")
    visualize_grid(grid, start, goal, dijkstra_path)

    # 11. Visualize A* path
    print("Displaying A* path...")
    visualize_grid(grid, start, goal, a_star_path)
    print("BFS total cost:", calculate_path_cost(grid, bfs_path))
    print("Dijkstra total cost:", calculate_path_cost(grid, dijkstra_path))
    print("A* total cost:", calculate_path_cost(grid, a_star_path))


   
    # 12. Algorithm comparison
    print("\n--- ALGORITHM COMPARISON ---")
    print(f"{'Algorithm':<12} {'Cost':<10} {'Length':<10} {'Explored':<10}")
    print("-" * 42)

    results = [
        ("BFS", bfs_path, bfs_explored),
        ("Dijkstra", dijkstra_path, dijkstra_explored),
        ("A*", a_star_path, a_star_explored)
    ]

    for name, path, explored in results:
        if path is None:
            print(f"{name:<12} No path found")
        else:
            cost = calculate_path_cost(grid, path)
            length = len(path) - 1
            print(f"{name:<12} {cost:<10} {length:<10} {explored:<10}")

if __name__ == "__main__":
    main()
