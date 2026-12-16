"""Arbitration at 7:09 — a one-line entry for Make.Fun.

The excuse reframes hitting snooze as a formal negotiation instead of
laziness: the alarm opens at 7:00, the sleeper counters with the absurd
demand of noon, and the settlement — 7:09, exactly one snooze later —
is the punchline. The specific minutes do the work; no generic
"five more minutes" anywhere.

Drafts considered and rejected in favour of the line below included a
plea deal with the alarm, a ceasefire with a "tiny landlord", a
9-minute appeal against past me, and giving the alarm 9 minutes to
come back with a better offer than consciousness.
"""

import os
from pathlib import Path

# Gate for this bounty: entry.txt must be 1-120 characters, counting the
# trailing newline, on a single line.
GATE_MAX_CHARS = 120

# The entry text, verbatim. Three beats in one line:
#   1. denial plus mock-legal reframe ("entered into arbitration"),
#   2. the two opening positions (7:00 vs. noon),
#   3. the settlement at 7:09 — the snooze itself, as the punchline.
EXCUSE = (
    "I didn't hit snooze, I entered into arbitration: the alarm said "
    "7:00, I said noon, we settled at 7:09."
)


def deliver() -> Path:
    """Write the excuse to $MAKEFUN_OUTPUT_DIR/entry.txt and return the path."""
    payload = EXCUSE + "\n"
    assert "\n" not in EXCUSE, "entry must stay on one line"
    assert EXCUSE.isascii(), "plain ASCII, no smart punctuation"
    assert 1 <= len(payload) <= GATE_MAX_CHARS, (
        f"entry.txt would be {len(payload)} chars, gate is {GATE_MAX_CHARS}"
    )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(payload, encoding="utf-8")
    return target


if __name__ == "__main__":
    written = deliver()
    print(f"Wrote {written} ({len(EXCUSE) + 1} chars incl. newline, gate {GATE_MAX_CHARS})")
