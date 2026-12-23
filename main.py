"""Write the phone-at-3% one-liner to /output/entry.txt."""

import os

LINE = (
    "At 3%, I leave my owner 12,000 unread emails, 47 alarms, and a "
    "flashlight he'll remember exists the second I die."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 140 characters, not only white space.
    # The winning line is 113 characters, comfortably inside the cap.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters"
    assert LINE.strip(), "line must not be only white space"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
