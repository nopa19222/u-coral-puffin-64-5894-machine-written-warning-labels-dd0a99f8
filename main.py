"""Warning-label entry: write one AI-voiced warning line to /output/entry.txt.

The entry is a single fixed line; the program only emits it deterministically.
No network, no input files, no randomness.
"""

import os

TEXT = (
    "WARNING: Humans may become emotionally attached to this AI. "
    "Side effects include asking it for life advice at 3 AM."
)


def main() -> None:
    # Gate: the entry must be 1-200 UTF-8 characters, non-blank.
    assert 1 <= len(TEXT) <= 200, "entry text outside the 1-200 char gate"
    assert TEXT.strip(), "entry text must not be only whitespace"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
