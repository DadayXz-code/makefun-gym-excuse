"""The Funniest Gym Excuse — make.fun entry.

Writes one original one-line excuse for skipping the gym today to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (falling back to ``/output``).

The line is a fixed, hand-written string: the program is fully
deterministic, uses only the Python standard library, and writes
nothing anywhere except the output directory.
"""

import os
import sys

# The excuse: a relatable setup (laundry day), a small escalation, and
# the payoff landing on the last few words — the washing machine, not
# the author, is the one doing reps today.
EXCUSE = (
    "Skipped the gym today — my workout clothes are in the wash, "
    "my motivation is in the wash, and honestly the washing machine "
    "is the only thing in this house doing reps today."
)


def main() -> int:
    # The gate requires 1-200 characters of non-whitespace UTF-8 text.
    # Fail loudly instead of writing an entry the gate would refuse.
    if not 1 <= len(EXCUSE) <= 200 or not EXCUSE.strip():
        print("excuse fails the 1-200 character gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(EXCUSE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
