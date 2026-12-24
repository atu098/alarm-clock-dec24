#!/usr/bin/env python3
"""Write one funny line: an alarm clock's excuse for not waking you."""

# Draft notes
# 1. The brief wants the alarm clock speaking in its own guilty voice.
# 2. A generic "my batteries died" excuse is too predictable to win pairs.
# 3. "I hit snooze on myself" is the core image the brief asks for.
# 4. Recursion sharpens it: the clock set an alarm for itself.
# 5. Snoozing that alarm mirrors exactly what the human always does.
# 6. The backup-alarm twist lands because the backup is also the clock.
# 7. "We both overslept" makes clock and owner partners in the failure.
# 8. Concrete numbers (a set time, a snooze count) beat vague lateness.
# 9. Keep one sentence so it reads as a single quotable line.
# 10. No links, no lists, no second line: the gate caps at 160 chars.
# 11. Avoid blaming the human; the clock must own the failure itself.
# 12. A microwave/popcorn dream was funny but wandered off the snooze theme.
# 13. A "rehearsing this excuse" meta ending was clever but less visual.
# 14. The recursive version is shortest, clearest, and most repeatable.
# 15. Apology first ("Sorry") sets the guilty tone in one word.
# 16. Final check: voice, twist, guilt, one line, under the cap.

import os
import sys

ENTRY = (
    "Sorry, I set an alarm for myself to wake you at 7:00, snoozed it "
    "nine times, and my backup alarm was also me, so we both overslept."
)

MAX_CHARS = 160


def check_gate(text):
    """Mirror the sealed gate: UTF-8 text, 1-160 chars, not only space."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    return text


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    text = check_gate(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    print(f"wrote {len(text)} chars to {path}: {text}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
