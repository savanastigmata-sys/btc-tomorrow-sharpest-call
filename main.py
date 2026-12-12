"""BTC Tomorrow: one exact close call, one catalyst, one sentence.

The call is anchored to the freshest levels available on 12 Dec 2026:
spot had rebounded to about $48,109 after Friday's $45,620 flush, and
Sunday's weekly close only needs to hold above $46,492 to snap nine
straight red weeks. That dated weekly-close line is the single catalyst:
shorts who pressed the flush must cover into it, lifting the close
toward $49,650, still below the $51,600 realized-price wall.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

CALL = (
    "BTC closes Sunday, Dec. 13 at $49,650 as shorts cover into a weekly "
    "close above $46,492, snapping nine red weeks after Friday's $45,620 flush."
)

MAX_CHARS = 160
MIN_CHARS = 60


def validate(text):
    """Enforce the gate: one UTF-8 sentence inside the character cap."""
    if not isinstance(text, str):
        raise TypeError("call must be text")
    stripped = text.strip()
    if not stripped:
        raise ValueError("call must not be blank")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("call must be a single line")
    if not MIN_CHARS <= len(stripped) <= MAX_CHARS:
        raise ValueError("call length outside the allowed window")
    if stripped.count(".") < 2:
        raise ValueError("call needs a dated level and a full stop")
    for token in ("BTC", "$49,650", "$46,492", "$45,620"):
        if token not in stripped:
            raise ValueError("call is missing a concrete level: " + token)
    hedges = ("maybe", "might", "could", "perhaps", "either")
    lowered = stripped.lower()
    for hedge in hedges:
        if hedge in lowered:
            raise ValueError("call must carry conviction, found: " + hedge)
    # Direction must read at a glance: covering shorts plus a close above
    # the weekly line is unambiguously up, never a both-ways straddle.
    if "shorts cover" not in lowered or "above" not in lowered:
        raise ValueError("call direction is not unambiguous")
    if "sunday" not in lowered or "dec. 13" not in lowered:
        raise ValueError("call must be dated for tomorrow")
    # Smaller text wins an exact tie, so keep the byte count honest.
    if len(stripped.encode("utf-8")) > MAX_CHARS:
        raise ValueError("call exceeds the byte budget")
    return stripped


def output_path():
    """Grader writes under /output; local runs fall back beside main.py."""
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output", "entry.txt")


def main():
    text = validate(CALL)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
