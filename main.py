"""Entry point: python main.py"""

import argparse
import os

os.environ.setdefault("PYGAME_HIDE_SUPPORT_PROMPT", "1")

from game import Game  # noqa: E402  (must follow the env var above)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Dodge the falling obstacles.")
    parser.add_argument(
        "--max-frames",
        type=int,
        default=None,
        help="quit automatically after this many frames (for testing)",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.max_frames is not None and args.max_frames <= 0:
        raise SystemExit("--max-frames must be a positive number")
    Game().run(max_frames=args.max_frames)


if __name__ == "__main__":
    main()
