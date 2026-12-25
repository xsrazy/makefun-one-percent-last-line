"""One Percent, One Last Line.

Writes the single winning final line to /output/entry.txt as UTF-8
with no trailing newline. The line came out of a head-to-head duel
between assistant-written candidates and GPT+ candidates (20 lines in
all); the GPT+ line won 47/50 against the assistant champion's 46/50
because it treats a dying phone like a person dictating funeral
wishes, then lands the second beat on the cloud storage subscription
the owner is already paying for: the ashes have somewhere to go, and
the rent, apparently, is covered. Sixty-five characters, two beats,
no wasted word.
"""

import os

LINE = "Scatter my ashes in the cloud. Apparently you're paying for room."


def main():
    # Gate: one line, under 160 characters, not only whitespace.
    assert 1 <= len(LINE) < 160 and LINE.strip() and "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
