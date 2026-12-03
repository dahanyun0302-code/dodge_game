"""Falling obstacles and the spawner that creates them over time."""

import random

import pygame

from settings import (
    COLOR_OBSTACLE,
    OBSTACLE_MAX_SPEED,
    OBSTACLE_MIN_SPEED,
    OBSTACLE_SIZE,
    SPAWN_INTERVAL,
)


class Obstacle:
    def __init__(self, x: int, speed: float) -> None:
        self._y = float(-OBSTACLE_SIZE)  # start just above the visible area
        self._speed = speed
        self.rect = pygame.Rect(x, round(self._y), OBSTACLE_SIZE, OBSTACLE_SIZE)

    def update(self, dt: float) -> None:
        self._y += self._speed * dt
        self.rect.y = round(self._y)

    def is_off_screen(self, screen_height: int) -> bool:
        return self.rect.top >= screen_height

    def draw(self, surface: pygame.Surface) -> None:
        pygame.draw.rect(surface, COLOR_OBSTACLE, self.rect, border_radius=4)


class ObstacleSpawner:
    """Returns new obstacles once every `interval` seconds of game time."""

    def __init__(
        self,
        screen_width: int,
        rng: random.Random,
        interval: float = SPAWN_INTERVAL,
    ) -> None:
        if interval <= 0:
            raise ValueError("spawn interval must be positive")
        self._max_x = screen_width - OBSTACLE_SIZE
        self._rng = rng
        self._interval = interval
        self._elapsed = 0.0

    def update(self, dt: float) -> list[Obstacle]:
        self._elapsed += dt
        spawned = []
        while self._elapsed >= self._interval:
            self._elapsed -= self._interval
            spawned.append(self._create())
        return spawned

    def _create(self) -> Obstacle:
        x = self._rng.randint(0, self._max_x)
        speed = self._rng.uniform(OBSTACLE_MIN_SPEED, OBSTACLE_MAX_SPEED)
        return Obstacle(x, speed)
