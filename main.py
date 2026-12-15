#!/usr/bin/env python3
"""The Fridge Texts at 3AM - one-line entry.

Candidates drafted in-session:
1. "3:04 a.m.: you ate the last cheesecake slice standing in my light,
   blamed the dog, and left the fork in the sink. I have footage.
   It's called memory."
2. "u up? the spinach from March 9 just filed a missing-person report,
   the milk expired Tuesday, and you still open me like answers live
   behind the pickles."
3. "3 a.m. and you're back for 'one bite' of the Nov 28 lasagna - bold,
   from the man who told his doctor he 'doesn't really do leftovers.'"

Rejected 2: two jokes compete (missing spinach, pickle answers) and the
3am moment is implied rather than staged. Rejected 3: funny, but the
doctor lie is a familiar leftovers gag and the fridge is only a narrator.
Kept 1: the fridge is the injured witness, the cheesecake/dog/fork beats
are concrete and visual, and the punchline lands last.
"""

import hashlib
import os
from pathlib import Path

ENTRY = (
    "3:04 a.m.: you ate the last cheesecake slice standing in my light, "
    "blamed the dog, and left the fork in the sink. I have footage. "
    "It's called memory."
)


EXPECTED_SHA256 = "5723538945df516c77553f40580ce806a35978399834784fa3dc77a23e6d7252"


def validate(text: str) -> None:
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    if "\n" in text or not text.strip():
        raise ValueError("entry must be one non-empty line")
    beats = ["3:04 a.m.", "cheesecake", "blamed the dog", "fork in the sink",
             "I have footage.", "It's called memory."]
    positions = [text.index(beat) for beat in beats]
    if positions != sorted(positions):
        raise ValueError("joke beats out of order; punchline must land last")
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError("entry text drifted from the pinned line")


def output_path() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    if Path("/output").is_dir() and os.access("/output", os.W_OK):
        return Path("/output/entry.txt")
    return Path("entry.txt")


def main() -> None:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")
    if path.read_text(encoding="utf-8") != ENTRY + "\n":
        raise ValueError("read-back mismatch")
    print(ENTRY)


if __name__ == "__main__":
    main()
