"""Reviewed, Sat Upon, Closed.

Writes a single short line to the output directory: the out-of-office
email auto-reply a cat sets up while its owner is away on vacation.
The joke is built like a real auto-reply, then settled the feline
way -- the message is reviewed, sat on, and closed with no action.
"""

import os

LINE = (
    "Automatic reply: my owner is on vacation. I have reviewed your "
    "email, sat on it, and decided it requires no further action."
)


def main() -> None:
    """Write the single auto-reply line to entry.txt."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(LINE + "\n")


if __name__ == "__main__":
    main()
