#!/usr/bin/env python3
"""Write a one-line Bitcoin price call for Friday 2026-12-18 to entry.txt."""

import os

LINE = (
    "BTC $97,385 on Fri Dec 18: spot-ETF bids lift thin year-end books, "
    "but dealer hedging into expiry pins price below the crowded "
    "$100k call strike."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
