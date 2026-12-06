"""Write the excuse blurted out right after wiping production.

The program writes a single one-line excuse to /output/entry.txt and
then reads it back to prove the file holds exactly the intended line.

The line is short, spoken-sounding, and lands its surprise at the end:
the backups were inside the very database that just got wiped. At 67
characters it sits comfortably inside the gate of 1 to 140 characters.
"""

import os

LINE = "Don't panic, the backups are— oh. The backups were IN the database."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    # Read the file back: it must hold exactly the intended line and
    # stay inside the gate of 1 to 140 characters.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE + "\n", "entry.txt does not match the intended line"
    assert 1 <= len(LINE) <= 140, "line outside the 1-140 character gate"


if __name__ == "__main__":
    main()
