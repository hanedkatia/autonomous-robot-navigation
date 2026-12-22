# Autonomous Robot Navigation

A Python-based project exploring autonomous navigation in grid environments through classical pathfinding algorithms. The project implements and compares **Breadth-First Search (BFS), Dijkstra's algorithm, and A\*** to investigate their performance in environments with obstacles and different terrain traversal costs.

## Project Overview

The objective is to simulate an autonomous agent navigating from a starting position to a target while avoiding obstacles and minimizing its travel cost.

The environment is represented as a two-dimensional grid in which:
- Cells can be walkable or blocked by obstacles.
- Different cells can have different traversal costs.
- The agent can move in four directions: up, down, left, and right.

## Implemented Algorithms

| Algorithm | Description |
| BFS | Finds a path with the minimum number of steps in an unweighted grid. |
| Dijkstra | Finds a minimum-cost path in a weighted environment. |
| A* | Uses the Manhattan distance heuristic to guide the search toward the goal. |

All three algorithms return the computed path and the number of explored nodes.

## Features

- Grid-based environment modeling.
- Obstacle generation and terrain cost configuration.
- Pathfinding using BFS, Dijkstra, and A*.
- Path cost calculation.
- Visualization of computed paths.
- Comparison of path length, total cost, and explored nodes.
- Benchmarking across different grid sizes.
- Automated tests using `pytest`.

## Benchmark Results

The algorithms were evaluated on deterministic randomly generated grids with obstacles and variable terrain costs.

Example results:

| Grid size | Algorithm | Path cost | Explored nodes |
| 5 × 5 | BFS | 12 | 21 |
| 5 × 5 | Dijkstra | 8 | 17 |
| 5 × 5 | A* | 8 | 14 |
| 20 × 20 | BFS | 73 | 325 |
| 20 × 20 | Dijkstra | 38 | 323 |
| 20 × 20 | A* | 38 | 118 |
| 50 × 50 | BFS | 135 | 2000 |
| 50 × 50 | Dijkstra | 105 | 1994 |
| 50 × 50 | A* | 105 | 650 |

These results illustrate that BFS minimizes the number of steps rather than the total traversal cost, whereas Dijkstra and A* find minimum-cost paths. In these benchmark scenarios, A* explores fewer nodes than Dijkstra.

*Note: Results correspond to specific deterministic test scenarios and are not universal performance guarantees.*

## Benchmark Visualisation

The benchmark compares BFS, Dijkstra and A* across five grid sizes, using randomly generated obstacles and weighted terrain costs.

### Explored Nodes
![Explored Nodes](results/explored_nodes.png)

### Execution Time
![Execution Time](results/execution_time.png)

### Path Cost
![Path Cost](results/path_cost.png)

### Key Findings

On the 50 × 50 benchmark grid, A* explored 67.4% fewer nodes than Dijkstra while achieving the same optimal path cost. It also ran approximately 3.17 times faster in this experiment.

These results demonstrate the benefits of heuristic-based pathfinding in the tested environment.

## Installation

Clone the repository:

```bash
git clone https://github.com/hanedkatia/autonomous-robot-navigation.git
cd autonomous-robot-navigation
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the main simulation:

```bash
python main.py
```

Run the benchmark:

```bash
python benchmark.py
```

## Tests

Run the automated test suite:

```bash
python -m pytest -v
```

The tests cover:
- Path existence.
- Shortest-path behavior of BFS.
- Optimal-cost agreement between Dijkstra and A*.
- Unreachable goals.
- Start and goal being the same position.

## Technologies

- Python
- Algorithm design and graph search
- Data structures: queues, priority queues, dictionaries, and sets
- Matplotlib
- Pytest
- Git and GitHub

## Future Improvements

- Implement additional heuristic functions.
- Extend the environment to support more complex movement models.
- Explore dynamic obstacles.
- Investigate reinforcement learning approaches for autonomous navigation.

## Author

Sara Katia Haned

GitHub: [@hanedkatia](https://github.com/hanedkatia)
