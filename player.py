"""Player character controlled with the left/right arrow keys."""

import pygame

from settings import (
    COLOR_PLAYER,
    PLAYER_BOTTOM_MARGIN,
    PLAYER_HEIGHT,
    PLAYER_SPEED,
    PLAYER_WIDTH,
)


class Player:
    def __init__(self, screen_width: int, screen_height: int) -> None:
        self._max_x = screen_width - PLAYER_WIDTH
        # Float position keeps slow movement smooth; rect holds the rounded value.
        self._x = self._max_x / 2
        top = screen_height - PLAYER_HEIGHT - PLAYER_BOTTOM_MARGIN
        self.rect = pygame.Rect(round(self._x), top, PLAYER_WIDTH, PLAYER_HEIGHT)

    def update(self, dt: float, move_left: bool, move_right: bool) -> None:
        direction = int(move_right) - int(move_left)
        new_x = self._x + direction * PLAYER_SPEED * dt
        self._x = max(0.0, min(new_x, float(self._max_x)))
        self.rect.x = round(self._x)

    def draw(self, surface: pygame.Surface) -> None:
        pygame.draw.rect(surface, COLOR_PLAYER, self.rect, border_radius=8)
