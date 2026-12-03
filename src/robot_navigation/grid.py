

class Grid:
    def __init__(self, rows, cols, obstacles=None, terrain_costs=None):
        self.rows = rows
        self.cols = cols

        self.obstacles = obstacles if obstacles is not None else set()

        # Cost of entering specific terrain cells
        self.terrain_costs = (
            terrain_costs if terrain_costs is not None else {}
        )

    def is_valid(self, position):
        row, col = position

        return (
            0 <= row < self.rows
            and 0 <= col < self.cols
        )

    def is_walkable(self, position):
        return (
            self.is_valid(position)
            and position not in self.obstacles
        )

    def get_neighbors(self, position):
        row, col = position

        directions = [
            (-1, 0),
            (1, 0),
            (0, -1),
            (0, 1)
        ]

        neighbors = []

        for dr, dc in directions:
            new_position = (row + dr, col + dc)

            if self.is_walkable(new_position):
                neighbors.append(new_position)

        return neighbors

    def get_cost(self, position):
        return self.terrain_costs.get(position, 1)
