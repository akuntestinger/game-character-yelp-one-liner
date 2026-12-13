#!/usr/bin/env python3
"""Entry for make.fun: Your Game Character's One-Line Yelp Review of How You Play.

Writes one line, in the game character's own voice, to /output/entry.txt.
Deterministic, stdlib only, no network, no randomness.
"""

import os

ENTRY = (
    "★☆☆☆☆ He spent 2 hours sculpting my cheekbones, then kept a bucket "
    "helmet on me for 60 hours. Nobody has seen my face since the "
    "tutorial — not even me. The star is for the cheekbones."
)


MAX_CHARS = 199


def check_entry(text: str) -> str:
    # The gate accepts 1..199 characters on a single line; fail loudly
    # here rather than silently handing the judge an invalid entry.
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1..199 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    return text


def main() -> None:
    # The grader reads /output/entry.txt; MAKEFUN_OUTPUT_DIR lets the
    # same program be smoke-tested locally without touching /output.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    created = not os.path.isdir(output_dir)
    os.makedirs(output_dir, mode=0o755, exist_ok=True)
    if created:
        os.chmod(output_dir, 0o755)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(check_entry(ENTRY))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
