
from collections import deque


def bfs(grid, start, goal):
    # 1. Initialize the queue
    queue = deque([start])

    # 2. Remember visited positions
    visited = {start}

    # 3. Remember where each position comes from
    parents = {start: None}

    while queue:

        # Get the oldest position
        current = queue.popleft()

        # Have we reached the goal?
        if current == goal:
            break

        # Explore accessible neighbors
        for neighbor in grid.get_neighbors(current):

            if neighbor not in visited:

                visited.add(neighbor)

                parents[neighbor] = current

                queue.append(neighbor)

    # 4. Check whether the goal was reached
    if goal not in parents:
        return None

    # 5. Reconstruct the path
    path = []
    current = goal

    while current is not None:
        path.append(current)
        current = parents[current]

    path.reverse()

    return path
