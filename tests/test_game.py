import random

import pygame

from game import Game, GameState
from obstacle import Obstacle
from settings import OBSTACLE_SIZE, SCREEN_HEIGHT


def make_game(tmp_path, controlled_spawns: bool = True) -> Game:
    """A game already in PLAYING state that saves its record to a temp file."""
    game = Game(random.Random(0), high_score_path=tmp_path / "HIGH_SCORE.TXT")
    game.start()
    if controlled_spawns:
        game.spawner.update = lambda dt: []  # keep tests in control of obstacles
    return game


def test_new_game_waits_on_start_screen(tmp_path):
    game = Game(random.Random(0), high_score_path=tmp_path / "HIGH_SCORE.TXT")
    assert game.state is GameState.READY

    game.update(1.0, False, True)
    assert game.obstacles == []

    game.handle_key(pygame.K_SPACE)
    assert game.state is GameState.PLAYING


def test_dodged_obstacle_scores_one_point(tmp_path):
    game = make_game(tmp_path)
    far_from_player = 0 if game.player.rect.left > 100 else 400
    game.obstacles = [Obstacle(x=far_from_player, speed=SCREEN_HEIGHT)]

    game.update(1.0, False, False)  # still on screen
    assert game.score == 0
    game.update(1.0, False, False)  # now below the bottom edge
    assert game.score == 1
    assert game.obstacles == []
    assert game.state is GameState.PLAYING


def test_collision_ends_game_without_scoring(tmp_path):
    game = make_game(tmp_path)
    # Speed chosen so that after 1 s the obstacle's top lands on the player's top.
    fall_distance = game.player.rect.top + OBSTACLE_SIZE
    game.obstacles = [Obstacle(x=game.player.rect.x, speed=fall_distance)]

    game.update(1.0, False, False)
    assert game.state is GameState.GAME_OVER
    assert game.score == 0


def test_updates_are_ignored_after_game_over(tmp_path):
    game = make_game(tmp_path)
    game.state = GameState.GAME_OVER
    start_x = game.player.rect.x
    game.update(0.5, False, True)
    assert game.player.rect.x == start_x


def test_restart_key_clears_round(tmp_path):
    game = make_game(tmp_path)
    game.score = 5
    game.state = GameState.GAME_OVER
    game.obstacles = [Obstacle(x=0, speed=100)]

    game.handle_key(pygame.K_r)
    assert game.state is GameState.PLAYING
    assert game.score == 0
    assert game.obstacles == []


def test_escape_requests_quit(tmp_path):
    game = make_game(tmp_path)
    assert game.handle_key(pygame.K_ESCAPE) is False


def test_spawner_feeds_obstacles_into_game(tmp_path):
    game = make_game(tmp_path, controlled_spawns=False)
    game.update(0.05, False, False)
    assert game.obstacles == []
    for _ in range(12):  # 0.65 s total > 0.6 s spawn interval
        game.update(0.05, False, False)
    assert len(game.obstacles) >= 1
