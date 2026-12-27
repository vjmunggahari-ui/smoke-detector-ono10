#!/usr/bin/env python3
"""Smoke Detector Restaurant Review.

Writes the entry line to /output/entry.txt (OUTPUT_DIR overrides the
directory for local testing). The review is the detector's verdict in
three beats: the menu's claim, the pan's truth, and the alarm that
only stopped when dinner was carried outside like a tiny smoking
handbag.
"""
import os

LINE = (
    "The menu said 'seared'. The pan said arson. I said BEEP until "
    "the chef carried dinner outside like a tiny smoking handbag."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.txt")
    with open(dest, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    # Read back and assert the competition gate: UTF-8, one line,
    # 1-180 characters, not only white space.
    with open(dest, encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE + "\n"
    assert "\n" not in written.strip()
    assert 1 <= len(written.strip()) <= 180
    assert written.strip()


if __name__ == "__main__":
    main()
