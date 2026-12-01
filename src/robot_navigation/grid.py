
class Grid:
    def __init__(self, rows, cols, obstacles=None):
        self.rows = rows
        self.cols = cols
        self.obstacles = obstacles if obstacles is not None else set()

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
            (-1, 0),  # Up
            (1, 0),   # Down
            (0, -1),  # Left
            (0, 1)    # Right
        ]

        neighbors = []

        for dr, dc in directions:
            new_position = (row + dr, col + dc)

            if self.is_walkable(new_position):
                neighbors.append(new_position)

        return neighbors
