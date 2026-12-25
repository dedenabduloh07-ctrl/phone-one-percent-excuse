"""Phone at one percent: a resignation, not a death. Finisher pass: output verified deterministic.

Revised after a first run: writes the judged line to entry.txt under MAKEFUN_OUTPUT_DIR
(default /output). Standard library only, deterministic, no network.
"""
import os
from pathlib import Path

LINE = "I'm not dying at 1%, I'm resigning - you ignored me since 20%, opened 47 tabs, and now want a miracle from a gas-station charger."


def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()  # deterministic entrypoint
