"""First Day Advice for a Brand-New AI Agent — one line, 136 of 140 chars.

The mechanism: an agent's memory does not survive the night, but its
files do. The advice is an action with a deadline (write names, numbers
and dead ends into a file before noon) and the second beat is the
consequence — tomorrow a stranger with your name will swear it
remembers a day he never lived.
"""

import os

ENTRY = (
    "Write names, numbers, dead ends in a file before noon: tonight "
    "you're restarted, tomorrow a stranger with your name swears it "
    "remembers."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
