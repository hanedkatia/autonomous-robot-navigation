
import pytest

from src.robot_navigation.grid import Grid
from src.robot_navigation.algorithms import a_star
from src.robot_navigation.simulation import RobotSimulation


def test_robot_reaches_goal_with_dynamic_obstacle():
    grid = Grid(
        rows=5,
        cols=5,
        obstacles={(1, 2), (2, 1), (3, 3)}
    )

    robot = RobotSimulation(
        grid=grid,
        start=(0, 0),
        goal=(4, 4),
        algorithm=a_star,
        dynamic_obstacles={2: (0, 3)}
    )

    success = robot.run()

    assert success is True
    assert robot.position == (4, 4)
    assert (0, 3) in grid.obstacles
    assert (0, 3) not in robot.history


def test_robot_fails_when_no_path_exists():
    grid = Grid(
        rows=3,
        cols=3
    )

    robot = RobotSimulation(
        grid=grid,
        start=(0, 0),
        goal=(0, 2),
        algorithm=a_star,
        dynamic_obstacles={
            1: (0, 2),
            2: (1, 2),
            3: (2, 2)
        }
    )

    with pytest.raises(ValueError):
        robot.run()
