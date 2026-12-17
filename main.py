"""Explain Your Job to Grandma in One Line — entry program.

Writes one sentence (at most 25 words) explaining a modern job so a
grandmother understands it and laughs, to /output/entry.txt.
Deterministic: the same line on every run.
"""

import os

# Revision after pairwise self-judge + winner-calibrated gate (see
# candidates.md): the cybersecurity line beat the church-noticeboard
# runner-up on laugh-out-loud — a physical prop (free tractor), a human
# target (grown men), and the twist in the final clause ("is not real").
# Job explained: cybersecurity analyst. The analogy is true to the work:
# most break-ins start with someone clicking a too-good-to-be-true lure,
# so guarding the gate is mostly stopping exactly that click.
LINE = (
    "I guard the village gate for 8,000 computers, mostly by telling "
    "grown men the free tractor in their inbox is not real."
)


def main() -> None:
    path = "/output/entry.txt"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
