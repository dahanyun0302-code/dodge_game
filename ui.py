"""Screen drawing for the HUD, start screen and game-over screen.

Text is ASCII on purpose: pygame's built-in font has no Korean glyphs.
"""

from typing import Optional

import pygame

from settings import (
    COLOR_ACCENT,
    COLOR_HINT,
    COLOR_OVERLAY,
    COLOR_TEXT,
    FONT_SIZE,
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
    SMALL_FONT_SIZE,
    TITLE_FONT_SIZE,
)

HUD_MARGIN = 12
LINE_GAP = 8


class Fonts:
    def __init__(self) -> None:
        self.title = pygame.font.Font(None, TITLE_FONT_SIZE)
        self.body = pygame.font.Font(None, FONT_SIZE)
        self.small = pygame.font.Font(None, SMALL_FONT_SIZE)


# (text, font, color); BLANK adds an empty line of spacing.
Line = Optional[tuple[str, pygame.font.Font, tuple[int, int, int]]]
BLANK: Line = None


def _render(line: Line, fonts: Fonts) -> pygame.Surface:
    if line is BLANK:
        return pygame.Surface((0, fonts.small.get_height()))
    text, font, color = line
    return font.render(text, True, color)


def _draw_menu(surface: pygame.Surface, fonts: Fonts, lines: list[Line]) -> None:
    """Dims the game behind it and draws the lines centered on screen."""
    overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
    overlay.fill(COLOR_OVERLAY)
    surface.blit(overlay, (0, 0))

    images = [_render(line, fonts) for line in lines]
    total_height = sum(i.get_height() for i in images) + LINE_GAP * (len(images) - 1)
    y = (SCREEN_HEIGHT - total_height) // 2
    for image in images:
        surface.blit(image, image.get_rect(midtop=(SCREEN_WIDTH // 2, y)))
        y += image.get_height() + LINE_GAP


def draw_hud(surface: pygame.Surface, fonts: Fonts, score: int, high_score: int) -> None:
    score_image = fonts.body.render(f"Score: {score}", True, COLOR_TEXT)
    surface.blit(score_image, (HUD_MARGIN, HUD_MARGIN))
    best_image = fonts.body.render(f"Best: {high_score}", True, COLOR_TEXT)
    surface.blit(best_image, best_image.get_rect(topright=(SCREEN_WIDTH - HUD_MARGIN, HUD_MARGIN)))


def draw_start_screen(surface: pygame.Surface, fonts: Fonts, high_score: int) -> None:
    _draw_menu(surface, fonts, [
        ("DODGE GAME", fonts.title, COLOR_ACCENT),
        BLANK,
        ("HOW TO PLAY", fonts.body, COLOR_TEXT),
        ("LEFT / RIGHT arrow : move", fonts.small, COLOR_TEXT),
        ("Dodge the red blocks", fonts.small, COLOR_TEXT),
        ("+1 point for each block dodged", fonts.small, COLOR_TEXT),
        BLANK,
        (f"Best: {high_score}", fonts.body, COLOR_TEXT),
        BLANK,
        ("Press SPACE to start", fonts.body, COLOR_ACCENT),
        ("ESC : quit", fonts.small, COLOR_HINT),
    ])


def draw_game_over_screen(
    surface: pygame.Surface,
    fonts: Fonts,
    score: int,
    high_score: int,
    is_new_record: bool,
) -> None:
    record_line = ("NEW HIGH SCORE!", fonts.body, COLOR_ACCENT)
    _draw_menu(surface, fonts, [
        ("GAME OVER", fonts.title, COLOR_ACCENT),
        BLANK,
        (f"Score: {score}", fonts.body, COLOR_TEXT),
        (f"Best: {high_score}", fonts.body, COLOR_TEXT),
        *([record_line] if is_new_record else []),
        BLANK,
        ("R : restart", fonts.small, COLOR_TEXT),
        ("ESC : quit", fonts.small, COLOR_HINT),
    ])
