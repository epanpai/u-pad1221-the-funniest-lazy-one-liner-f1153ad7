#!/usr/bin/env python3
"""Entry for make.fun: The Funniest Lazy One-Liner.

The program writes a single joke about being lazy to
/output/entry.txt. Gate: UTF-8 text of 1 to 200 characters.

Final line (107 characters):
    My robot vacuum gets stuck on the same rug every day; I
    supervise from the couch — finally, I'm management.

Why this line: the setup is a specific, modern laziness — a
machine bought to do the cleaning, failing at the same rug daily.
The narrator's response is not rescue but supervision from the
couch, and the last word reframes doing nothing as a promotion:
management. It avoids the stock lazy tropes (snooze buttons,
future-me, soaking pans, chargers across the room), every clause
moves toward the punchline, and nothing follows it. Draft one
spelled out buying the vacuum to avoid cleaning; the revision cut
that explanation, added "same rug every day" for the repeated
failure, and ended on the promotion instead of the couch.

Deterministic, standard library only, no network, no secrets.
Local check: MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

JOKE = (
    "My robot vacuum gets stuck on the same rug every day; "
    "I supervise from the couch — finally, I'm management."
)


def emit() -> Path:
    """Write the one-liner, refusing anything outside the gate."""
    if not 1 <= len(JOKE) <= 200:
        raise ValueError(f"joke is {len(JOKE)} characters, gate is 1-200")
    if "\n" in JOKE or "\r" in JOKE:
        raise ValueError("joke must be a single line")
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(JOKE + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    emit()
