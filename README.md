# Autonomous Robot Navigation

A Python-based autonomous robot navigation project implementing and comparing classical pathfinding algorithms in grid-based environments. It explores **Breadth-First Search (BFS), Dijkstra's algorithm, and A\*** in environments with static obstacles, dynamic obstacles, and weighted terrain.

## Project Overview

The objective is to simulate an autonomous robot navigating from a starting position to a target while avoiding obstacles and minimizing its travel cost.

The environment is represented as a two-dimensional grid where:
- Cells can be walkable or blocked by obstacles.
- Different cells can have different traversal costs.
- The robot can move in four directions: up, down, left, and right.
- Dynamic obstacles can appear during navigation, requiring the robot to recalculate its path.

## Implemented Algorithms

| Algorithm | Description |
|---|---|
| BFS | Finds the path with the fewest steps in an unweighted grid. |
| Dijkstra | Finds an optimal minimum-cost path in weighted environments. |
| A* | Uses the Manhattan distance heuristic to guide the search toward the goal. |

All algorithms return the computed path and the number of explored nodes.

## Features

- Grid-based environment modeling.
- Static obstacle management.
- Weighted terrain and traversal cost calculation.
- BFS, Dijkstra, and A* pathfinding.
- Dynamic obstacle detection and path recalculation.
- Robot movement simulation.
- Animated visualization of robot navigation.
- Performance comparison between pathfinding algorithms.
- Automated benchmarking across multiple grid sizes.
- Graphical performance analysis using Matplotlib.
- Automated testing with Pytest.

## Dynamic Obstacle Simulation

The robot can encounter obstacles that appear during navigation.

When a new obstacle appears:
1. The obstacle is added to the environment.
2. The current path is recalculated.
3. The robot follows the updated path.
4. Navigation continues until the goal is reached or no valid path exists.

This feature demonstrates the ability to adapt navigation decisions to changes in the environment.

## Benchmark Results

The algorithms are evaluated using deterministic randomly generated grids containing obstacles and weighted terrain.

The benchmark:
- Tests grid sizes from 5 × 5 to 50 × 50.
- Uses multiple repetitions for execution-time measurements.
- Measures explored nodes, execution time, and path cost.
- Generates comparative performance graphs.
- Checks the optimal-cost agreement between Dijkstra and A*.

### Benchmark Visualizations

**Explored Nodes**

![Explored Nodes](results/explored_nodes.png)

**Execution Time**

![Execution Time](results/execution_time.png)

**Path Cost**

![Path Cost](results/path_cost.png)

### Key Findings

- BFS minimizes the number of steps, but does not necessarily minimize traversal cost in weighted environments.
- Dijkstra guarantees an optimal minimum-cost path for non-negative movement costs.
- A* uses a heuristic to guide exploration toward the goal.
- In the tested scenarios, A* generally explores fewer nodes than Dijkstra while maintaining optimal path costs.

*Benchmark results depend on grid configuration, obstacle placement, and terrain costs.*

## Installation

Clone the repository:

```bash
git clone https://github.com/hanedkatia/autonomous-robot-navigation.git
cd autonomous-robot-navigation
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the robot navigation simulation:

```bash
python run_simulation.py
```

Run the algorithm comparison with dynamic obstacles:

```bash
python compare_algorithms.py
```

Run the performance benchmark:

```bash
python benchmark.py
```

## Tests

Run the automated test suite:

```bash
python -m pytest -v
```

The test suite covers:
- Path existence.
- BFS shortest-path behavior.
- Optimal-cost agreement between Dijkstra and A*.
- Unreachable goals.
- Start and goal being the same position.
- Robot navigation with dynamic obstacles.
- Failure when no valid path exists.

## Technologies

- Python
- Algorithm design and graph search
- BFS, Dijkstra, and A*
- Data structures: queues, priority queues, dictionaries, and sets
- Matplotlib
- Pytest
- Git and GitHub

## Future Improvements

- Additional heuristic functions.
- More complex robot movement models.
- Reinforcement learning for autonomous navigation.

## Author

Sara Katia Haned

GitHub: [@hanedkatia](https://github.com/hanedkatia)