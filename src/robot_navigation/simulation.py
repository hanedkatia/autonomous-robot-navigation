class RobotSimulation:

    def __init__(self, grid, start, goal, algorithm):
        self.grid = grid
        self.position = start
        self.goal = goal
        self.algorithm = algorithm
        self.history = [start]

    def run(self):

        while self.position != self.goal:

            path, explored = self.algorithm(
                self.grid,
                self.position,
                self.goal
            )

            if path is None:
                print("No path available.")
                return False

            self.position = path[1]
            self.history.append(self.position)

            print(f"Robot position: {self.position}")

        print("Goal reached!")
        return True