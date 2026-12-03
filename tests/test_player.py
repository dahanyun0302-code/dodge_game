from player import Player
from settings import PLAYER_SPEED, PLAYER_WIDTH, SCREEN_HEIGHT, SCREEN_WIDTH


def make_player() -> Player:
    return Player(SCREEN_WIDTH, SCREEN_HEIGHT)


def test_starts_centered_near_bottom():
    player = make_player()
    assert player.rect.centerx in (SCREEN_WIDTH // 2, SCREEN_WIDTH // 2 + 1)
    assert player.rect.bottom < SCREEN_HEIGHT


def test_moves_left_and_right_by_speed_times_dt():
    player = make_player()
    start = player.rect.x

    player.update(0.1, move_left=False, move_right=True)
    assert player.rect.x == start + round(PLAYER_SPEED * 0.1)

    player.update(0.1, move_left=True, move_right=False)
    assert player.rect.x == start


def test_both_keys_cancel_out():
    player = make_player()
    start = player.rect.x
    player.update(0.1, move_left=True, move_right=True)
    assert player.rect.x == start


def test_cannot_leave_screen_on_either_side():
    player = make_player()
    player.update(10.0, move_left=True, move_right=False)
    assert player.rect.left == 0

    player.update(10.0, move_left=False, move_right=True)
    assert player.rect.right == SCREEN_WIDTH
    assert player.rect.x == SCREEN_WIDTH - PLAYER_WIDTH
