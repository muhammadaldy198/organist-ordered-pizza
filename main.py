#!/usr/bin/env python3
"""Write the one-line apology entry."""
import os

# One line, read aloud, punch word last.

LINE = (
    "Sorry — I was certain the funeral livestream was muted, "
    "so I unmuted it; the mourners heard the organist ordering pizza."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    targets = [os.path.join(output_dir, "entry.txt")]
    for target in targets:
        try:
            directory = os.path.dirname(target)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
        except OSError:
            if target == targets[-1]:
                raise


if __name__ == "__main__":
    main()
