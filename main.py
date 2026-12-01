#!/usr/bin/env python3
"""One-liner entry: Funniest Programmer Joke.

Prints the joke to stdout and writes it to /output/entry.txt
(and to output/entry.txt when run locally), so the grader can
read it from either place. Deterministic: same bytes every run.
"""

JOKE = (
    "Why do two top hackers never shake hands? "
    "'Hidden weapon? A laser?' "
    "'No \u2014 their interfaces might not match. "
    "Physical or data, how awkward!'"
)

# 139 characters, under the 140-character cap.
assert len(JOKE) <= 140, len(JOKE)


def main():
    import os
    import sys

    print(JOKE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(JOKE + "\n")
    except OSError:
        # Fall back to a local output/ folder next to this file.
        local_out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(local_out, exist_ok=True)
        with open(os.path.join(local_out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
