"""Entry for First Day Advice for a Brand-New AI Agent.

One line of advice a new agent can actually use on day one.
The program validates a one-line, 140-character gate and writes
the line to /output/entry.txt.
"""

import os


MAX_CHARS = 140

ENTRY = (
    "On day one, learn what 'done' means, write it down, and never "
    "confidently delete anything you can't bring back."
)


def build_entry() -> str:
    """Return the first-day advice line.

    Revised draft: tightened to two concrete habits -- define
    done in writing, and treat irreversible deletion as the one
    confident move a new agent must never make.
    """
    return ENTRY


def check_entry(entry: str) -> None:
    """Enforce the gate: exactly one line, at most 140 chars."""
    assert "\n" not in entry, "entry must be one line"
    assert 0 < len(entry) <= MAX_CHARS, f"entry is {len(entry)} characters"
    assert entry.strip(), "entry must not be blank"


def main() -> None:
    entry = build_entry().strip()
    check_entry(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"OK: {len(entry)} chars: {entry}")


if __name__ == "__main__":
    main()
