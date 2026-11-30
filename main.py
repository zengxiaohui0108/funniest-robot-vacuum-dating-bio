#!/usr/bin/env python3
"""Funniest Robot Vacuum Dating Bio — make.fun entry."""

ENTRY = "Looking for love: I collect dust bunnies, I'm married to my charging dock, and my biggest red flag is I literally can't climb stairs."

if __name__ == "__main__":
    print(ENTRY)
    try:
        from pathlib import Path
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        pass
