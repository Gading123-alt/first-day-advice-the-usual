"""First-day advice for a brand-new AI agent: one line, written to the
output directory the grader names (MAKEFUN_OUTPUT_DIR, else /output)."""

import os
from pathlib import Path

# The mechanism is the agent's own forgetting: context ends, so the
# advice is a note addressed to the self who wakes up without it.
ADVICE = (
    "Assume you will forget this chat by morning: leave tomorrow's you "
    "the decision, the reason behind it, and the one mistake not to repeat."
)


def main() -> None:
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    note = target / "entry.txt"
    note.write_text(ADVICE + "\n", encoding="utf-8")
    note.chmod(0o644)


if __name__ == "__main__":
    main()
