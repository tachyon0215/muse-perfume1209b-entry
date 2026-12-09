#!/usr/bin/env python3
"""Write the Madam Moiselle-inspired perfume recipe entry.

Deterministic, Python 3 standard library only. Writes the entry text
plus a trailing newline to entry.txt under MAKEFUN_OUTPUT_DIR, or
/output when that variable is not set.
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "10ml alcohol, drops: Top orange 4, mandarin 3, bergamot 3, orange blossom 2; "
    "Heart Turkish rose 5, jasmine 4, ylang ylang 2, mimosa 2; "
    "Base patchouli 3, white musk 4, vanilla 3, vetiver 2, tonka 2, opoponax 1. "
    "Rest 3 weeks dark, shake, filter. Patch test; flammable, avoid eyes."
)


def main() -> None:
    if not 1 <= len(ENTRY_TEXT) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(ENTRY_TEXT)}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
