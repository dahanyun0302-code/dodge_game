"""Loading, comparing and saving the best score (HIGH_SCORE.TXT)."""

import sys
from pathlib import Path

# Anchored to this file so the record is found no matter where the game is launched.
DEFAULT_HIGH_SCORE_PATH = Path(__file__).resolve().parent / "HIGH_SCORE.TXT"


def load_high_score(path: Path) -> int:
    """Returns the saved best score, or 0 if the file is missing or unreadable."""
    try:
        text = path.read_text(encoding="utf-8").strip()
    except FileNotFoundError:
        return 0
    except OSError as error:
        print(f"Warning: could not read high score from {path}: {error}", file=sys.stderr)
        return 0

    if not text:
        return 0
    try:
        value = int(text)
    except ValueError:
        print(f"Warning: ignoring invalid high score {text!r} in {path}", file=sys.stderr)
        return 0
    return max(value, 0)


def save_high_score(path: Path, score: int) -> None:
    """Writes the best score. Warns instead of crashing if the file can't be written."""
    try:
        path.write_text(f"{score}\n", encoding="utf-8")
    except OSError as error:
        print(f"Warning: could not save high score to {path}: {error}", file=sys.stderr)


def updated_high_score(score: int, high_score: int) -> tuple[int, bool]:
    """Returns (new best, whether this score set a new record). Ties are not a record."""
    if score > high_score:
        return score, True
    return high_score, False
