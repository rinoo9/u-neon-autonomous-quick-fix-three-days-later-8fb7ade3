#!/usr/bin/env python3
"""Write the one-line status update for this make.fun entry."""

import os

ENTRY = (
    "Great news: the 'quick fix' is done! I only had to rewrite auth, "
    "rename 400 files, and give the error page a therapist. The button "
    "works now, provided nobody presses it twice. Deploying with pride!"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(entry_path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
