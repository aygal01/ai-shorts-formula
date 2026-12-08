#!/usr/bin/env python3
"""Best AI Shorts Formula - Lock Hook, Caption & Retention.

Writes the formula (276 chars, inside the 1-280 gate) to /output/entry.txt
and prints it. Stdlib only, no network, fully deterministic.

The formula packs all five judged elements into one dense text:
  HOOK     - exact first 2 seconds: 06:00 alarm frame, first spoken line,
             and the open loop ("proof") it plants.
  CAPTIONS - word-by-word, bold white, yellow on money/time (the proof
             numbers), placed in the lower third.
  BEATS    - second-by-second map of the example Short "I Let My AI Farm
             a Testnet While I Slept": 0-5 alarm/balance, 5-15 the agent
             at 02:00, 03:30, 05:00, 15-22 the one failure, 22-30 final
             balance plus the question tomorrow's Short answers.
  TOOLS    - CapCut captions, ElevenLabs voice, 9:16 vertical.
  SERIES   - the same hook frame and nightly open question carry the
             three locks from one Short to the next.
"""

import os

FORMULA = (
    'HOOK 0-2s: 06:00 alarm; "My AI earned overnight - proof." '
    "CAPTIONS: word-by-word, bold white, yellow $/time, low third. "
    "BEATS: 0-5 balance, 5-15 agent 02:00,03:30,05:00, 15-22 1 failure, "
    '22-30 final+"Tomorrow: sold?" '
    "TOOLS: CapCut, ElevenLabs, 9:16. SERIES: same hook nightly."
)


def main() -> None:
    assert 1 <= len(FORMULA) <= 280, f"formula is {len(FORMULA)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)
    # Verify the round-trip: what the grader reads must be exactly this.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == FORMULA
    print(FORMULA)


if __name__ == "__main__":
    main()
