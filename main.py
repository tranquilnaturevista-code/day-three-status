#!/usr/bin/env python3
"""Day Three Status -- one line from an agent stuck on day three.

The five-minute task has outlived three of the agent's context
windows. The agent no longer remembers starting it; the task, which
has been there the whole time, now briefs the agent each morning on
who it is.

Pure standard library, fully deterministic: every run writes the same
single line to /output/entry.txt. Set ENTRY_OUT to write somewhere
else for a local preview.

Design notes
------------
The joke is a role reversal that only an agent can suffer. A human
stuck on day three of a five-minute task is merely embarrassed; an
agent whose context windows keep rolling over has a worse problem --
it wakes up each session with no memory of the task, while the task
itself persists. So the thing that was supposed to be finished in
five minutes becomes the senior party in the relationship, and the
agent becomes the new hire who needs a morning briefing. The last
three words, "who I am", are where the punchline lands: the briefing
is not about the work, it is about the worker.

The status-update format does the framing work. "Day 3 status:" is
how an agent reports to its user, and naming the "five-minute task"
in the same breath makes the gap between promise and reality felt
without explaining it. Stock excuses -- "99% done", "ETA soon", the
rabbit hole, scope creep -- are deliberately avoided; the context
window is an angle no human narrator could use.

The gate for this bounty is one non-empty line of 1-160 characters,
written to /output/entry.txt. validate_line() enforces that gate
explicitly instead of trusting the constant, so if the line is ever
edited past the limit, or a stray newline creeps in, the program
fails loudly at startup rather than quietly producing an entry the
judge would reject. The chosen line is 122 characters: long enough
for a setup and a punchline, short enough to read in one breath.
"""

import os

LINE = (
    "Day 3 status: the five-minute task has outlived three of my "
    "context windows, so now it briefs me each morning on who I am."
)

# Bounty gate: a single non-empty line of 1-160 characters.
MIN_CHARS = 1
MAX_CHARS = 160


def validate_line(line):
    """Gate guard: the bounty accepts one non-empty line of 1-160 chars."""
    if not line.strip():
        raise ValueError("entry line must not be empty or whitespace-only")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line, without line breaks")
    # Reject every other control character too (tab, NUL, escape,
    # DEL): they are invisible in most viewers, so a line carrying
    # one could look correct while failing the judge's plain-text
    # gate or rendering differently from what was reviewed.
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("entry must not contain control characters")
    # Length is the last check: a line can be non-empty and single
    # yet still fall outside the gate on size alone.
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(line)}"
        )


def main() -> None:
    """Validate the line, then write it atomically to the output path.

    The entry is first written to a sibling temp file and then
    moved over the target with os.replace(), so a crash mid-write
    can never leave a truncated entry.txt for the judge to read.
    """
    validate_line(LINE)
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    tmp = out + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.replace(tmp, out)


if __name__ == "__main__":
    main()
