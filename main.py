

from src.robot_navigation.grid import Grid
from src.robot_navigation.algorithms import bfs


def main():
    # 1. Create obstacles
    obstacles = {
        (1, 2),
        (2, 1),
        (3, 3)
    }

    # 2. Create the environment
    grid = Grid(
        rows=5,
        cols=5,
        obstacles=obstacles
    )

    # 3. Define start and goal positions
    start = (0, 0)
    goal = (4, 4)

    # 4. Define the robot's current position
    robot_position = (2, 2)

    # 5. Display information
    print("=== ROBOT NAVIGATION ===")
    print("Grid dimensions:", grid.rows, "x", grid.cols)
    print("Robot position:", robot_position)
    print("Obstacles:", grid.obstacles)

    # 6. Check whether the position is valid
    print("Is position valid?", grid.is_valid(robot_position))

    # 7. Find accessible neighboring positions
    neighbors = grid.get_neighbors(robot_position)
    print("Accessible neighbors:", neighbors)

 # Find the shortest path
    path = bfs(grid, start, goal)

    print("Shortest path:", path)

    # Display the grid and the path
    visualize_grid(grid, start, goal, path)



if __name__ == "__main__":
    main()
