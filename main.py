"""Your Pillow Texts You at Midnight entry, written deterministically.

Writes the entry to entry.txt inside $MAKEFUN_OUTPUT_DIR when set,
otherwise /output/entry.txt, falling back to ./entry.txt.
Stdlib only, no randomness, no network.
"""

import os
from pathlib import Path

# The pillow's midnight grievance list: drool, the stolen cool
# side, and the owner's public claim of sleeping like a baby.
# Ends with a period, as the brief requires.
ENTRY = (
    "It's midnight and we need to talk: you drooled on me, "
    "flipped me for the cool side, then told everyone you "
    "slept like a baby."
)

MAX_CHARS = 140


def candidate_paths():
    """Yield output locations in order of preference."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        yield Path(configured) / "entry.txt"
    yield Path("/output/entry.txt")
    yield Path("./entry.txt")


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY.endswith(".")
    payload = ENTRY + "\n"
    assert len(payload) <= MAX_CHARS
    last_error = None
    for target in candidate_paths():
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(payload, encoding="utf-8")
            return
        except OSError as error:
            last_error = error
    raise OSError("could not write entry.txt anywhere") from last_error


if __name__ == "__main__":
    main()
