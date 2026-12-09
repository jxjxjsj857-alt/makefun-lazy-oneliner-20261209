#!/usr/bin/env python3
"""Write the funniest lazy one-liner to /output/entry.txt.

Entry for make.fun's "The Funniest Lazy One-Liner" bounty: one line
about being lazy, no longer than 200 characters, judged head to head
by a comedy-club judge model.
"""
import os

ENTRY = "I started a journal to track my laziness \u2014 day one just says 'tired' and day two is blank."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
