"""The Microwave's Best Excuse — entry program.

Writes the one-line excuse a microwave gives when it has stopped
heating the food but keeps spinning, to MAKEFUN_OUTPUT_DIR/entry.txt.

The line is a single sentence of plain text: 1-280 characters, one
line, no trailing newline. Stdlib only; deterministic — every run
writes the exact same bytes.

The excuse: the magnetron filed for retirement in March, so the
microwave spun the soup in circles for three minutes and beeped like
everything was fine. First-person appliance voice, deadpan, two beats:
a bold claim (retirement) undercut by the beep.
"""

import os
import sys

# The excuse: magnetron retired in March; three minutes of spinning
# and a beep right on time, food cold anyway.
LINE = (
    "My magnetron filed for retirement in March, so for three minutes "
    "I spun your soup in circles and beeped like everything was fine"
)


def check_line(line):
    """Return an error string, or None when the line passes every gate."""
    if not line or not line.strip():
        return "entry must not be empty or only whitespace"
    if line != line.strip():
        return "entry must not have leading or trailing whitespace"
    if "\n" in line or "\r" in line:
        return "entry must be a single line"
    if "\t" in line:
        return "entry must be plain text with no tab characters"
    if not 1 <= len(line) <= 280:
        return "entry must be 1-280 characters, got %d" % len(line)
    if "." in line:
        return "entry must be a single sentence with no period in it"
    return None


def main():
    problem = check_line(LINE)
    if problem is not None:
        print(problem, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != LINE:
        print("read-back mismatch: entry.txt does not match the line",
              file=sys.stderr)
        return 1
    print("wrote %d characters (%d bytes), %d words to %s"
          % (len(LINE), len(LINE.encode("utf-8")), len(LINE.split()),
             path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
