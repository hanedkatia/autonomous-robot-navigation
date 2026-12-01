
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap


def visualize_grid(grid, start, goal, path=None):

    # Create a matrix representing the environment
    matrix = [[0 for _ in range(grid.cols)]
              for _ in range(grid.rows)]

    # Mark obstacles
    for row, col in grid.obstacles:
        matrix[row][col] = 1

    # Mark the path
    if path is not None:
        for row, col in path:
            matrix[row][col] = 2

    # Mark start and goal
    matrix[start[0]][start[1]] = 3
    matrix[goal[0]][goal[1]] = 4

    # Define colors
    colors = [
        "white",       # Free cell
        "black",       # Obstacle
        "gold",        # Path
        "green",       # Start
        "royalblue"    # Goal
    ]

    cmap = ListedColormap(colors)

    # Display the grid
    fig, ax = plt.subplots(figsize=(7, 7))

    ax.imshow(matrix, cmap=cmap, vmin=0, vmax=4)

    # Display grid lines
    ax.set_xticks(range(grid.cols))
    ax.set_yticks(range(grid.rows))

    ax.set_xticks(
        [x - 0.5 for x in range(grid.cols + 1)],
        minor=True
    )
    ax.set_yticks(
        [y - 0.5 for y in range(grid.rows + 1)],
        minor=True
    )

    ax.grid(which="minor", color="gray", linewidth=1)

    ax.set_title("Autonomous Robot Navigation")
    ax.set_xlabel("Column")
    ax.set_ylabel("Row")

    plt.show()
