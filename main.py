#!/usr/bin/env python3
"""A robot vacuum's dating bio, entered in make.fun's bounty."""

from pathlib import Path

ENTRY = "Looking for love: I collect dust bunnies, I'm married to my charging dock, and my biggest red flag is I literally can't climb stairs."


def save_entry(path: str = "/output/entry.txt") -> None:
    """Save the bio where the runner can read it, ignoring write errors."""
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY + "\n", encoding="utf-8")


def main() -> None:
    print(ENTRY)
    try:
        save_entry()
    except OSError:
        pass


if __name__ == "__main__":
    main()
