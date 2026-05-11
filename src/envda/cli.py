"""Command-line interface for envda."""

import argparse
from pathlib import Path

from .app import run


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Envda professional project starter with CLI support."
    )
    parser.add_argument(
        "--hello",
        default="world",
        help="Message target for the greeting.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path.cwd() / "envda_output.txt",
        help="Path where the result file is written.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    return run(message=args.hello, output=args.output)
