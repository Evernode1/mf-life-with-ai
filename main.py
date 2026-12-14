#!/usr/bin/env python3
"""Entry for make.fun bounty u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589.

Writes one original text to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, else /output). Standard library only,
deterministic: the same bytes on every run.
"""
import os

# The assistant remembers everything; its owner remembers nothing.

ENTRY = "My AI remembers my coffee order, my deadlines and my ex's birthday. I remember none of them — which is why it runs my life now."
MAX_CHARS = 140

def main():
    # Validate the cap before writing, so a bad edit fails loudly.
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print("wrote entry.txt (%d chars)" % len(ENTRY))

if __name__ == "__main__":
    main()
