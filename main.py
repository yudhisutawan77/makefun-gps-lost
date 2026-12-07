#!/usr/bin/env python3
"""GPS lost-driver one-liner for make.fun.

Writes exactly one joke line to the entry file. Output path resolution:
ENTRY_OUT (file or directory) > MAKEFUN_OUTPUT_DIR (directory)
> /output/entry.txt > ./entry.txt. The joke text is byte-identical
on every path.
"""

import os
import sys

JOKE_LINE = "You have arrived at your destination: a field of cows. The cows are expecting you."


def resolve_output_path():
    """Pick where entry.txt goes, following the resolver order above."""
    entry_out = os.environ.get("ENTRY_OUT", "")
    if entry_out:
        if os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out
    makefun_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if makefun_dir:
        return os.path.join(makefun_dir, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def write_entry(path, text):
    """Write the joke line as UTF-8, creating parent dirs as needed."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def check_gate(text):
    """Hard-fail unless the line passes the competition gate.

    Gate: UTF-8 text of 1 to 200 characters, not whitespace-only.
    Returns the character count so the caller can log it.
    """
    encoded = text.encode("utf-8")
    if not (1 <= len(text) <= 200):
        raise SystemExit(
            "gate failed: entry is %d characters, must be 1-200" % len(text)
        )
    if not text.strip():
        raise SystemExit("gate failed: entry is whitespace-only")
    if len(encoded) == 0:
        raise SystemExit("gate failed: entry is empty UTF-8")
    return len(text)


def main():
    chars = check_gate(JOKE_LINE)
    target = resolve_output_path()
    write_entry(target, JOKE_LINE)
    sys.stderr.write("wrote %d chars to %s\n" % (chars, target))
    return 0


if __name__ == "__main__":
    sys.exit(main())
