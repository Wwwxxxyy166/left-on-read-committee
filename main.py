import os

# Drafting notes
# Draft 1: saw it and panicked, believable but plain.
# A committee of one staring at the ceiling sharpens it.
# Rehearsing 'haha yeah' at 2 a.m. is the quotable twist.
# One sentence only, no links or handles, under 240.
# Final pass: believable reason, sharp twist, stands alone.

ENTRY = "I left you on read because my reply needed a committee, and the committee was just me staring at the ceiling at 2 a.m. rehearsing 'haha yeah'."
LIMIT = 240

assert 1 <= len(ENTRY) <= LIMIT
assert "\n" not in ENTRY

out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(ENTRY)
