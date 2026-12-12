
from collections import deque
import heapq



def bfs(grid, start, goal):
    queue = deque([start])
    visited = {start}
    parents = {start: None}
    explored_count = 0

    while queue:
        current = queue.popleft()
        explored_count += 1

        if current == goal:
            break

        for neighbor in grid.get_neighbors(current):
            if neighbor not in visited:
                visited.add(neighbor)
                parents[neighbor] = current
                queue.append(neighbor)

    if goal not in parents:
        return None, explored_count

    path = []
    current = goal

    while current is not None:
        path.append(current)
        current = parents[current]

    path.reverse()

    return path, explored_count


def dijkstra(grid, start, goal):
    priority_queue = [(0, start)]
    distances = {start: 0}
    parents = {start: None}
    explored_count = 0

    while priority_queue:
        current_cost, current = heapq.heappop(priority_queue)

        if current_cost > distances[current]:
            continue

        explored_count += 1

        if current == goal:
            break

        for neighbor in grid.get_neighbors(current):
            move_cost = grid.get_cost(neighbor)
            new_cost = current_cost + move_cost

            if neighbor not in distances or new_cost < distances[neighbor]:
                distances[neighbor] = new_cost
                parents[neighbor] = current
                heapq.heappush(priority_queue, (new_cost, neighbor))

    if goal not in parents:
        return None, explored_count

    path = []
    current = goal

    while current is not None:
        path.append(current)
        current = parents[current]

    path.reverse()

    return path, explored_count



def a_star(grid, start, goal):
    def heuristic(position):
        row, col = position
        goal_row, goal_col = goal
        return abs(row - goal_row) + abs(col - goal_col)

    priority_queue = [(heuristic(start), 0, start)]
    distances = {start: 0}
    parents = {start: None}
    explored_count = 0

    while priority_queue:
        _, current_cost, current = heapq.heappop(priority_queue)

        if current_cost > distances[current]:
            continue

        explored_count += 1

        if current == goal:
            break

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

    if goal not in parents:
        return None, explored_count

    path = []
    current = goal

    while current is not None:
        path.append(current)
        current = parents[current]

    path.reverse()

    return path, explored_count



def calculate_path_cost(grid, path):
    if path is None:
        return None

    total_cost = 0

    for position in path[1:]:
        total_cost += grid.get_cost(position)

    return total_cost
