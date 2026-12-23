
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch
from matplotlib.animation import FuncAnimation


def visualize_grid(grid, start, goal, path=None):

    # Create the matrix
    matrix = [[0 for _ in range(grid.cols)]
              for _ in range(grid.rows)]

    # Mark terrain costs
    for position, cost in grid.terrain_costs.items():
        row, col = position

        if cost >= 8:
            matrix[row][col] = 2
        elif cost > 1:
            matrix[row][col] = 1

    # Mark obstacles
    for row, col in grid.obstacles:
        matrix[row][col] = 3

    # Mark the path
    if path is not None:
        for row, col in path:
            matrix[row][col] = 4

    # Mark start and goal
    matrix[start[0]][start[1]] = 5
    matrix[goal[0]][goal[1]] = 6

    colors = [
        "white",       # Normal terrain
        "gold",        # Difficult terrain
        "saddlebrown", # Very difficult terrain
        "black",       # Obstacle
        "cyan",        # Path
        "green",       # Start
        "royalblue"    # Goal
    ]

    cmap = ListedColormap(colors)

    fig, ax = plt.subplots(figsize=(7, 7))

    ax.imshow(matrix, cmap=cmap, vmin=0, vmax=6)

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

    ax.set_title("Robot Navigation - Terrain Costs")
    ax.set_xlabel("Column")
    ax.set_ylabel("Row")

    legend_items = [
        Patch(color="white", label="Normal terrain (1)"),
        Patch(color="gold", label="Difficult terrain (3)"),
        Patch(color="saddlebrown", label="Very difficult terrain (8)"),
        Patch(color="black", label="Obstacle"),
        Patch(color="cyan", label="Path"),
        Patch(color="green", label="Start"),
        Patch(color="royalblue", label="Goal")
    ]

    ax.legend(handles=legend_items, bbox_to_anchor=(1.05, 1),
              loc="upper left")

    plt.tight_layout()
    plt.show()



def animate_simulation(grid, robot, interval=500):

    fig, ax = plt.subplots(figsize=(7, 7))

    colors = [
        "white",       # Normal terrain
        "gold",        # Difficult terrain
        "saddlebrown", # Very difficult terrain
        "black",       # Obstacles
        "cyan",        # Robot trajectory
        "green",       # Start
        "royalblue",   # Goal
        "red"          # Robot
    ]

    cmap = ListedColormap(colors)

    def update(frame):
        if not robot.finished:
            robot.step()

        matrix = [
            [0 for _ in range(grid.cols)]
            for _ in range(grid.rows)
        ]

        for (row, col), cost in grid.terrain_costs.items():
            if cost >= 8:
                matrix[row][col] = 2
            elif cost > 1:
                matrix[row][col] = 1

        for row, col in grid.obstacles:
            matrix[row][col] = 3

        for row, col in robot.history:
            matrix[row][col] = 4

        start = robot.history[0]
        matrix[start[0]][start[1]] = 5
        matrix[robot.goal[0]][robot.goal[1]] = 6

        row, col = robot.position
        matrix[row][col] = 7

        ax.clear()
        ax.imshow(matrix, cmap=cmap, vmin=0, vmax=7)

        ax.set_xticks(range(grid.cols))
        ax.set_yticks(range(grid.rows))
        ax.set_xticks([x - 0.5 for x in range(grid.cols + 1)], minor=True)
        ax.set_yticks([y - 0.5 for y in range(grid.rows + 1)], minor=True)
        ax.grid(which="minor", color="gray", linewidth=1)

        ax.set_title("Autonomous Robot Navigation")
        ax.set_xlabel("Column")
        ax.set_ylabel("Row")

    animation = FuncAnimation(
        fig,
        update,
        interval=interval,
        repeat=False,
        cache_frame_data=False
    )

    plt.tight_layout()
    plt.show()
