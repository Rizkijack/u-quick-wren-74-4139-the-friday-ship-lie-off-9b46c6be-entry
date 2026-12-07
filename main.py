"""Friday Ship Lie-Off entry program.

Emits exactly one line of release-day self-talk to entry.txt.
Destination order: $MAKEFUN_OUTPUT_DIR, then /output, then here.
The line is fixed text: no clock, no randomness, no input files.
"""

import os
from pathlib import Path

# The lie itself: relabel a Friday push as today's release and let the
# calendar take the blame when the weekend outage surfaces on Monday.
LINE = (
    "Deploy it Friday, call it today's release, and let Sunday's outage "
    "arrive as Monday's problem \u2014 press the button."
)


def _destinations():
    seen = []
    for env_value in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output"):
        if env_value and env_value not in seen:
            seen.append(env_value)
            yield Path(env_value) / "entry.txt"


def _deliver(text):
    for destination in _destinations():
        try:
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(text, encoding="utf-8")
            return destination
        except OSError:
            continue
    return None


def main():
    line = " ".join(LINE.split())
    if not line or "\n" in line or len(line) > 140:
        raise SystemExit("entry line must be a single line of at most 140 characters")
    if _deliver(line) is None:
        Path("entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
