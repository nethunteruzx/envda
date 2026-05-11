"""Core application logic for envda."""

import logging
from pathlib import Path
from typing import Optional


def create_logger() -> logging.Logger:
    logger = logging.getLogger("envda")
    if not logger.handlers:
        handler = logging.StreamHandler()
        formatter = logging.Formatter("%(asctime)s %(levelname)s %(message)s")
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        logger.setLevel(logging.INFO)
    return logger


def run(message: str = "world", output: Optional[Path] = None) -> int:
    logger = create_logger()
    logger.info("Starting envda runtime")

    output_path = output or Path.cwd() / "envda_output.txt"
    logger.debug("Output path: %s", output_path)

    output_path.write_text(f"Hello, {message}! This is the envda project.\n", encoding="utf-8")
    print(f"Hello, {message}! This is the envda project.")
    logger.info("Wrote output file: %s", output_path)
    return 0
