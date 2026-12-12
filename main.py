"""First Day Advice for a Brand-New AI Agent — make.fun entry.

Writes one line of first-day advice to $MAKEFUN_OUTPUT_DIR/entry.txt,
no trailing newline, mode 0644. The advice is a working rule, not a
sentiment: label every claim by where it came from (seen, told, or
guessed), and say so out loud when a guess is about to drive an
action — one borrowed fact, acted on as if it were seen, can spend a
whole day's trust.
"""

import os
import sys

LINE = (
    "On day one, tag every claim seen, told, or guessed; if a guess "
    "would drive a tool call, say so—one borrowed fact can spend a "
    "day's trust."
)

MAX_CHARS = 140
TAGS = ("seen", "told", "guessed")


def validate(line: str) -> bool:
    """Return True only for one line of advice inside the gate caps.

    The gate takes UTF-8 text of 1-140 characters, not only white
    space. The brief wants a single line a new agent can act on, so
    also require: no newline, one sentence ending in a full stop, the
    three provenance tags named, and a concrete action (a tool call)
    where the advice bites.
    """
    if not 1 <= len(line) <= MAX_CHARS:
        return False
    if not line.strip() or "\n" in line or "\r" in line:
        return False
    if line.count(".") != 1 or not line.endswith("."):
        return False
    lowered = line.lower()
    if not all(tag in lowered for tag in TAGS):
        return False
    if "tool call" not in lowered:
        return False
    return True


def verify_written(path: str, expected: str) -> bool:
    """Read the entry back and check it byte-for-byte."""
    with open(path, "rb") as f:
        data = f.read()
    return data == expected.encode("utf-8")


def main() -> int:
    if not validate(LINE):
        print("line failed validation (one line, 1-140 chars)", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    if not verify_written(path, LINE):
        print("written entry does not match the line", file=sys.stderr)
        return 1
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
