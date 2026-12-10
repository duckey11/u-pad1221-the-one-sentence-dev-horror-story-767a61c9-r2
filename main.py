#!/usr/bin/env python3
"""Write one one-sentence developer horror story to entry.txt."""

import os

ENTRY = "The log line nobody read for eight months murmured the breach started the morning we launched."


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    created = not os.path.isdir(output_dir)
    os.makedirs(output_dir, mode=0o755, exist_ok=True)
    if created:
        try:
            os.chmod(output_dir, 0o755)
        except OSError:
            pass
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
