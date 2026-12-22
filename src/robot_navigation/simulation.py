class RobotSimulation:

    def __init__(self, grid, start, goal, algorithm, dynamic_obstacles=None):
        self.grid = grid
        self.position = start
        self.goal = goal
        self.algorithm = algorithm
        self.history = [start]
        self.dynamic_obstacles = dynamic_obstacles or {}

    def run(self):

        while self.position != self.goal:

            moves_done = len(self.history) - 1

            # Check whether a new obstacle appears
            if moves_done in self.dynamic_obstacles:

                obstacle = self.dynamic_obstacles[moves_done]

                if not self.grid.is_valid(obstacle):
                    raise ValueError("Dynamic obstacle is outside the grid.")

                if obstacle in (self.position, self.goal):
                    raise ValueError("Obstacle cannot block the robot or goal.")

                self.grid.obstacles.add(obstacle)

                print(f"Dynamic obstacle appeared at: {obstacle}")
                print("Recalculating path...")

            # Recalculate the path
            path, explored = self.algorithm(
                self.grid,
                self.position,
                self.goal
            )

            if path is None:
                print("No path available.")
                return False

            # Move one step
            self.position = path[1]
            self.history.append(self.position)

            print(f"Robot position: {self.position}")

        print("Goal reached!")
        return True