import random

import pytest

from obstacle import Obstacle, ObstacleSpawner
from settings import OBSTACLE_SIZE, SCREEN_HEIGHT, SCREEN_WIDTH


def test_obstacle_starts_above_screen_and_falls():
    obstacle = Obstacle(x=100, speed=200)
    assert obstacle.rect.bottom <= 0

    obstacle.update(0.5)
    assert obstacle.rect.y == -OBSTACLE_SIZE + 100


def test_obstacle_reports_off_screen_only_after_passing_bottom():
    obstacle = Obstacle(x=0, speed=SCREEN_HEIGHT)
    obstacle.update(1.0)  # top is now at SCREEN_HEIGHT - size
    assert not obstacle.is_off_screen(SCREEN_HEIGHT)

    obstacle.update(OBSTACLE_SIZE / SCREEN_HEIGHT)
    assert obstacle.is_off_screen(SCREEN_HEIGHT)


def test_spawner_waits_for_interval():
    spawner = ObstacleSpawner(SCREEN_WIDTH, random.Random(1), interval=1.0)
    assert spawner.update(0.5) == []
    assert len(spawner.update(0.5)) == 1


def test_spawner_catches_up_after_long_frame():
    spawner = ObstacleSpawner(SCREEN_WIDTH, random.Random(1), interval=1.0)
    assert len(spawner.update(3.2)) == 3


def test_spawned_obstacles_fit_inside_screen_width():
    spawner = ObstacleSpawner(SCREEN_WIDTH, random.Random(42), interval=0.01)
    obstacles = spawner.update(10.0)
    assert len(obstacles) == 1000
    assert all(0 <= o.rect.left and o.rect.right <= SCREEN_WIDTH for o in obstacles)


def test_spawner_rejects_non_positive_interval():
    with pytest.raises(ValueError):
        ObstacleSpawner(SCREEN_WIDTH, random.Random(), interval=0)
