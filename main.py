"""The GPS Has No Idea Where You Are — make.fun entry.

Writes the winning one-liner to /output/entry.txt.
The line: a GPS that treats reaching a dead end as a personal best,
and congratulates driver and device alike. One scene, one idea:
the machine's cheerful confidence reframes its own failure as an
achievement. Chosen by a 20-candidate pairwise elimination judged
against the competition's five criteria in order.
"""

import os

TEXT = "You have reached a dead end. I have reached a personal best. Congratulations to us both."

# The gate allows 1-200 characters, one line; fail loudly instead of shipping an invalid entry.
assert 1 <= len(TEXT) <= 200, f"entry is {len(TEXT)} chars"
assert "\n" not in TEXT.strip(), "entry must be a single line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)

# Read back and verify: a silent short write must fail loudly here,
# not ship a truncated entry to the judge.
with open("/output/entry.txt", "r", encoding="utf-8") as f:
    written = f.read()
assert written == TEXT, f"entry.txt mismatch: wrote {len(TEXT)} chars, read back {len(written)}"
