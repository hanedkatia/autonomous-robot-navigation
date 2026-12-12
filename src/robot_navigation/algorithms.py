
from collections import deque
import heapq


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

def dijkstra(grid, start, goal):
    # 1. Initialize the priority queue
    priority_queue = [(0, start)]

    # 2. Store the shortest known distances
    distances = {start: 0}

    # 3. Store the parents
    parents = {start: None}

    while priority_queue:

        # Get the position with the lowest cost
        current_cost, current = heapq.heappop(priority_queue)

        # Ignore outdated entries
        if current_cost > distances[current]:
            continue

        # Have we reached the goal?
        if current == goal:
            break

        # Explore accessible neighbors
        for neighbor in grid.get_neighbors(current):

            # Cost of moving to this neighbor
            move_cost = grid.get_cost(neighbor)

            new_cost = current_cost + move_cost

            # Is this route better?
            if neighbor not in distances or new_cost < distances[neighbor]:

                distances[neighbor] = new_cost
                parents[neighbor] = current

                heapq.heappush(
                    priority_queue,
                    (new_cost, neighbor)
                )

    # 4. Check whether the goal is reachable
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


def a_star(grid, start, goal):
    # 1. Manhattan distance heuristic
    def heuristic(position):
        row, col = position
        goal_row, goal_col = goal

        return abs(row - goal_row) + abs(col - goal_col)

    # 2. Initialize the priority queue
    priority_queue = [(heuristic(start), 0, start)]

    # 3. Store the shortest known distances
    distances = {start: 0}

    # 4. Store the parents
    parents = {start: None}

    while priority_queue:

        # Get the position with the lowest estimated total cost
        _, current_cost, current = heapq.heappop(priority_queue)

        # Ignore outdated entries
        if current_cost > distances[current]:
            continue

        # Have we reached the goal?
        if current == goal:
            break

        # Explore accessible neighbors
        for neighbor in grid.get_neighbors(current):

            move_cost = grid.get_cost(neighbor)
            new_cost = current_cost + move_cost

            if neighbor not in distances or new_cost < distances[neighbor]:

                distances[neighbor] = new_cost
                parents[neighbor] = current

                estimated_total_cost = new_cost + heuristic(neighbor)

                heapq.heappush(
                    priority_queue,
                    (estimated_total_cost, new_cost, neighbor)
                )

    # 5. Check whether the goal is reachable
    if goal not in parents:
        return None

    # 6. Reconstruct the path
    path = []
    current = goal

    while current is not None:
        path.append(current)
        current = parents[current]

    path.reverse()

    return path










def calculate_path_cost(grid, path):
    if path is None:
        return None

    total_cost = 0

    # The starting cell is not charged
    for position in path[1:]:
        total_cost += grid.get_cost(position)

    return total_cost