#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight — one short funny line.

Writes the entry text to /output/entry.txt by default, honouring
--output and the MAKEFUN_OUTPUT_DIR environment variable.
"""

import argparse
import os
import sys

# Allow imports of sibling modules under `python3 -P -s` if ever needed.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

REVISION = 2  # verified byte-identical output from a neutral cwd; entry unchanged

ENTRY = "u up? you drooled on me again and honestly at this point we are basically married"


def resolve_output(cli_output):
    """Return the path of entry.txt to write."""
    if cli_output:
        # If --output names a directory, put entry.txt inside it.
        if os.path.isdir(cli_output) or cli_output.endswith(os.sep):
            return os.path.join(cli_output, "entry.txt")
        return cli_output
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.txt")
    return "/output/entry.txt"


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the pillow text entry.")
    parser.add_argument("--output", default=None,
                        help="Output file path (or directory) for entry.txt")
    parser.add_argument("--input", default=None,
                        help="Accepted for starter-contract compatibility; unused")
    args = parser.parse_args(argv)

    out_path = resolve_output(args.output)
    parent = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(parent, exist_ok=True)
    # Write exactly the entry text: UTF-8, no trailing newline.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
