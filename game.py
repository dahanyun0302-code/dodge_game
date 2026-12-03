"""Game state, per-frame logic and the main loop."""

import random
from enum import Enum, auto
from pathlib import Path
from typing import Callable, Optional

import pygame

import ui
from high_score import (
    DEFAULT_HIGH_SCORE_PATH,
    load_high_score,
    save_high_score,
    updated_high_score,
)
from obstacle import Obstacle, ObstacleSpawner
from player import Player
from settings import (
    COLOR_BACKGROUND,
    FPS,
    MAX_FRAME_DT,
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
    WINDOW_TITLE,
)

# Returns (move_left, move_right) for the current frame.
InputSource = Callable[[], tuple[bool, bool]]


def read_arrow_keys() -> tuple[bool, bool]:
    keys = pygame.key.get_pressed()
    return keys[pygame.K_LEFT], keys[pygame.K_RIGHT]


class GameState(Enum):
    READY = auto()
    PLAYING = auto()
    GAME_OVER = auto()


# Key that starts a new round from each non-playing screen.
START_KEYS = {GameState.READY: pygame.K_SPACE, GameState.GAME_OVER: pygame.K_r}


class Game:
    """Logic (update) is independent of the display so it can be tested headless."""

    def __init__(
        self,
        rng: Optional[random.Random] = None,
        high_score_path: Path = DEFAULT_HIGH_SCORE_PATH,
    ) -> None:
        self._rng = rng or random.Random()
        self._high_score_path = high_score_path
        self.high_score = load_high_score(high_score_path)
        self._reset_round()
        self.state = GameState.READY

    def _reset_round(self) -> None:
        self.player = Player(SCREEN_WIDTH, SCREEN_HEIGHT)
        self.spawner = ObstacleSpawner(SCREEN_WIDTH, self._rng)
        self.obstacles: list[Obstacle] = []
        self.score = 0
        self.is_new_record = False

    def start(self) -> None:
        """Begins a fresh round (from the start screen or after game over)."""
        self._reset_round()
        self.state = GameState.PLAYING

    def update(self, dt: float, move_left: bool, move_right: bool) -> None:
        if self.state is not GameState.PLAYING:
            return
        self.player.update(dt, move_left, move_right)
        self.obstacles.extend(self.spawner.update(dt))
        for obstacle in self.obstacles:
            obstacle.update(dt)

        # Score first: an obstacle that already left the screen cannot hit the player.
        remaining = [o for o in self.obstacles if not o.is_off_screen(SCREEN_HEIGHT)]
        self.score += len(self.obstacles) - len(remaining)  # +1 per dodged obstacle
        self.obstacles = remaining

        if any(self.player.rect.colliderect(o.rect) for o in self.obstacles):
            self._end_round()

    def _end_round(self) -> None:
        """Runs once per round, on the switch to GAME_OVER."""
        self.state = GameState.GAME_OVER
        self.high_score, self.is_new_record = updated_high_score(self.score, self.high_score)
        if self.is_new_record:
            save_high_score(self._high_score_path, self.high_score)

    def draw(self, surface: pygame.Surface, fonts: ui.Fonts) -> None:
        surface.fill(COLOR_BACKGROUND)
        for obstacle in self.obstacles:
            obstacle.draw(surface)
        self.player.draw(surface)

        if self.state is GameState.READY:
            ui.draw_start_screen(surface, fonts, self.high_score)
        elif self.state is GameState.PLAYING:
            ui.draw_hud(surface, fonts, self.score, self.high_score)
        else:
            ui.draw_game_over_screen(
                surface, fonts, self.score, self.high_score, self.is_new_record
            )

    def handle_key(self, key: int) -> bool:
        """Reacts to a key press. Returns False when the game should quit."""
        if key == pygame.K_ESCAPE:
            return False
        if START_KEYS.get(self.state) == key:
            self.start()
        return True

    def _handle_events(self) -> bool:
        """Processes window/key events. Returns False when the game should quit."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN and not self.handle_key(event.key):
                return False
        return True

    def run(
        self,
        max_frames: Optional[int] = None,
        input_source: InputSource = read_arrow_keys,
    ) -> None:
        """Opens the window and loops until quit (or until max_frames, for testing)."""
        pygame.display.init()
        pygame.font.init()
        try:
            screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
            pygame.display.set_caption(WINDOW_TITLE)
            fonts = ui.Fonts()
            clock = pygame.time.Clock()
            frame = 0
            while self._handle_events():
                if max_frames is not None and frame >= max_frames:
                    break
                dt = min(clock.tick(FPS) / 1000, MAX_FRAME_DT)
                move_left, move_right = input_source()
                self.update(dt, move_left, move_right)
                self.draw(screen, fonts)
                pygame.display.flip()
                frame += 1
        finally:
            pygame.quit()
