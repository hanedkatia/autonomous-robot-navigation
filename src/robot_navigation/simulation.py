
class RobotSimulation:

    def __init__(self, grid, start, goal, algorithm, dynamic_obstacles=None):
        self.grid = grid
        self.position = start
        self.goal = goal
        self.algorithm = algorithm
        self.history = [start]
        self.dynamic_obstacles = dynamic_obstacles or {}

        self.finished = False
        self.success = None

        self.recalculations = 0
        self.total_explored = 0
        self.path = []

    def calculate_path(self):
        path, explored = self.algorithm(
            self.grid, self.position, self.goal
        )

        self.total_explored += explored
        self.path = path

        return path is not None

    def step(self):
        if self.finished:
            return False

        moves_done = len(self.history) - 1
        obstacle_added = False

        if moves_done in self.dynamic_obstacles:
            obstacle = self.dynamic_obstacles[moves_done]

            if not self.grid.is_valid(obstacle):
                raise ValueError("Dynamic obstacle is outside the grid.")

            if obstacle in (self.position, self.goal):
                raise ValueError("Obstacle cannot block the robot or goal.")

            self.grid.obstacles.add(obstacle)
            obstacle_added = True

            print(f"Dynamic obstacle appeared at: {obstacle}")

        if not self.path or obstacle_added and obstacle in self.path:
            if obstacle_added:
                self.recalculations += 1
                print("Recalculating path...")

            if not self.calculate_path():
                self.finished = True
                self.success = False
                print("No valid path exists.")
                return False

        self.path.pop(0)

        if not self.path:
            self.finished = True
            self.success = self.position == self.goal
            return False

        self.position = self.path[0]
        self.history.append(self.position)

        print(f"Robot position: {self.position}")

        if self.position == self.goal:
            self.finished = True
            self.success = True
            print("Goal reached!")

        return True

    def run(self):
        while not self.finished:
            self.step()

        return self.success

