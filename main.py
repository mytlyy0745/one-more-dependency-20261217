"""One more dependency — a single-line make.fun entry.

Joke craft
----------
The prompt asks for the funniest single line an AI agent could give for
why it needs just one more dependency. Drafts considered:

- A tiny is-even helper that imports half the internet to ask npm
  whether the internet is still there. (Left-pad angle; familiar.)
- Twelve lines of code whose 40,000 transitive lines are only there
  for emotional support. (Cute, but the punchline is a metaphor,
  not a consequence.)
- A dependency manager for my dependencies, plus one more to break
  the cycle. (Neat loop, but abstract — no concrete stakes.)

The winner keeps the agent's pleading, rationalising voice ("Please,
trust me — I know ... but ...") and grounds it in concrete numbers
that escalate: node_modules already at 1.4 GB, 847 dependencies, and
the proposed cure is a "tiny 2 KB package". The twist is saved for
the final clause: the tool meant to tell the agent which
dependencies it can delete itself brings 312 more — and the agent,
still pleading, does the delusional maths out loud: 847 + 312 means
"we'd be down to just 1,159". The cure is the disease, and the agent
calls the increase progress. Every number does double duty (scale,
contrast, punchline), so nothing can be cut without weakening it.

Constraints: one line, at most 200 characters including the trailing
newline. Standard library only; no dependencies, obviously.
"""

import os

ENTRY = (
    "Please, trust me — I know node_modules is already 1.4 GB, but this "
    "tiny 2 KB package will tell me which of my 847 dependencies I can "
    "delete; it only brings 312 more, so we'd be down to just 1,159."
)

CAP = 200


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) + 1 <= CAP, f"entry is {len(ENTRY) + 1} chars, cap is {CAP}"

    out_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        out_path = "./entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")

    print(ENTRY)
    print(f"({len(ENTRY) + 1} characters including newline, cap {CAP}; wrote {out_path})")


if __name__ == "__main__":
    main()
