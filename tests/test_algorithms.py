
from src.robot_navigation.grid import Grid
from src.robot_navigation.algorithms import (
    bfs, dijkstra, a_star, calculate_path_cost
)


def create_simple_grid():
    return Grid(
        rows=5,
        cols=5,
        obstacles={(1, 1), (1, 2), (3, 3)},
        terrain_costs={
            (0, 1): 5,
            (2, 0): 8
        }
    )


def test_bfs_finds_path():
    grid = create_simple_grid()

    path, explored = bfs(grid, (0, 0), (4, 4))

    assert path is not None
    assert path[0] == (0, 0)
    assert path[-1] == (4, 4)
    assert explored > 0


def test_bfs_finds_shortest_path():
    grid = create_simple_grid()

    path, _ = bfs(grid, (0, 0), (4, 4))

    assert len(path) - 1 == 8


def test_dijkstra_and_astar_find_same_optimal_cost():
    grid = create_simple_grid()

    dijkstra_path, _ = dijkstra(grid, (0, 0), (4, 4))
    a_star_path, _ = a_star(grid, (0, 0), (4, 4))

    assert dijkstra_path is not None
    assert a_star_path is not None

    assert calculate_path_cost(grid, dijkstra_path) == (
        calculate_path_cost(grid, a_star_path)
    )


def test_no_path_exists():
    grid = Grid(
        rows=3,
        cols=3,
        obstacles={
            (1, 0),
            (1, 1),
            (1, 2)
        }
    )

    start = (0, 0)
    goal = (2, 2)

    bfs_path, _ = bfs(grid, start, goal)
    dijkstra_path, _ = dijkstra(grid, start, goal)
    a_star_path, _ = a_star(grid, start, goal)

    assert bfs_path is None
    assert dijkstra_path is None
    assert a_star_path is None


def test_start_equals_goal():
    grid = Grid(rows=3, cols=3)

    start = (1, 1)

    for algorithm in (bfs, dijkstra, a_star):
        path, explored = algorithm(grid, start, start)

        assert path == [start]
        assert explored == 1
        assert calculate_path_cost(grid, path) == 0
