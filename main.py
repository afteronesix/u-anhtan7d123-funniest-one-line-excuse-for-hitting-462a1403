"""Write the funniest snooze excuse to entry.txt.

Candidates weighed: negotiating with the pillow, dream overtime,
villain monologue. The monologue wins: urgent, visual, and the
password twist explains exactly why five minutes matters.
"""

import os

LINE = (
    "Five more minutes — I was mid-dream saving the world, and the "
    "villain just monologued his password."
)


def main():
    # Gate: 1-200 characters, one sentence.
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE and LINE.strip()
    assert LINE.startswith("Five more minutes")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
