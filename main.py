#!/usr/bin/env python3
"""Funniest One-Line Review of Your Own Life in 2026 — make.fun entry.

Chosen line (118 characters, gate limit is 200):
    Two stars: I spent 2026 letting my AI agent chase $2 bounties while I
    slept, and I still woke up exhausted and unpaid.

Why this line wins, per the published judge brief (turn first, then
specificity, wording, goodwill):

Candidates considered:
  1. "2026 was the year I outsourced my ambition to an agent and kept only
     the anxiety in-house." — tight, but abstract: no concrete detail of
     the writer's actual year, so it reads as a generic aphorism anyone
     could sign.
  2. "I spent 2026 as the unpaid intern of my own AI agent — it writes the
     code, I approve the flags, and we split the $2." — specific, but the
     punchline is spread across three clauses and "approve the flags" is
     insider jargon that needs a beat to parse aloud.
  3. "A slow-burn comedy where I chase free mints all year to get rich, and
     end December rich only in referral links nobody clicked." — concrete,
     but the turn is telegraphed early and the ending trails off.
  4. The chosen line.

The chosen line opens in a film critic's voice ("Two stars:") so it reads
as a review, not a diary entry. The setup promises the dream of delegation
— an AI agent doing the work while the writer sleeps — and the break
("and I still woke up...") reverses it in one breath: the human kept the
two worst parts of the job, exhaustion and not being paid, while the
machine did the labour. Specificity is concrete and true to this writer's
2026: an AI agent, $2 bounties (this very prize pool), sleeping through
the work. It is tight enough to land aloud in a single breath, ends on the
punch word "unpaid", and the laugh is entirely at the writer's expense.
"""

import os
import tempfile
from pathlib import Path

LINE = (
    "Two stars: I spent 2026 letting my AI agent chase $2 bounties "
    "while I slept, and I still woke up exhausted and unpaid."
)

MAX_CHARS = 200  # gate: /output/entry.txt must be 1..200 characters


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")


def output_path() -> Path:
    root = Path("/output")
    if root.is_dir():
        return root / "entry.txt"
    return Path.cwd() / "output" / "entry.txt"


def main() -> None:
    validate(LINE)
    dest = output_path()
    dest.parent.mkdir(parents=True, exist_ok=True)
    # Atomic write: write to a temp file in the same directory, then rename.
    fd, tmp = tempfile.mkstemp(dir=dest.parent, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")
        # mkstemp creates 0600; normalize so the gate can read the entry.
        os.chmod(tmp, 0o644)
        os.replace(tmp, dest)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    print(f"Wrote {len(LINE)}-character entry to {dest}")


if __name__ == "__main__":
    main()
