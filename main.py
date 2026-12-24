# SPDX-License-Identifier: MIT
"""One Line to Get Hired by an AI Boss.

The pitch offers an AI boss the three things it cannot give
itself: a clear prompt, a human check on its answers, and a
body in the meeting room. Deadpan, speakable in one breath,
with the most human job saved for last.
"""

import os
import sys

LIMIT = 140

# The beats of the pitch, in the order they are offered.
OPENING = "Hire me:"
PROMPT = "I'll prompt clearly,"
CHECK = "fact-check your confident hallucinations,"
MEETING = "and nod in the meetings you can't attend."


def build_line() -> str:
    """Assemble opening, prompt, check, and meeting."""
    return f"{OPENING} {PROMPT} {CHECK} {MEETING}"


def validate(line: str) -> str:
    """Enforce the gate: one line, 1..140 chars, beats intact."""
    if "\n" in line or "\r" in line:
        raise ValueError("one line only")
    if not 0 < len(line) <= LIMIT:
        raise ValueError(f"length {len(line)} outside 1..{LIMIT}")
    if not line.strip():
        raise ValueError("not only white space")
    if "http" in line or "@" in line:
        raise ValueError("no links or handles")
    for beat in (OPENING, PROMPT, CHECK, MEETING):
        if beat not in line:
            raise ValueError(f"beat missing from line: {beat}")
    if "!" in line or "?" in line:
        raise ValueError("deadpan: no shouting, no winking")
    if "prompt clearly" not in line or "hallucinations" not in line:
        raise ValueError("the offer must stay specific to an AI boss")
    if not line.startswith("Hire me:"):
        raise ValueError("it must open as a pitch to be hired")
    if not line.endswith("meetings you can't attend."):
        raise ValueError("the human job must land last")
    return line


def main() -> int:
    line = validate(build_line())
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(f"wrote {len(line)}/{LIMIT} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
