#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans — one-line warning label.

The label: "WARNING: Contains one (1) human. Side effects include
overthinking, midnight snacking, and confidently misremembering
everything."
Why it works against the brief: it reads exactly like a printed product
warning (the "Contains one (1) human" opener frames the person as the
contents), every side effect is painfully true and recognisable to
anyone, and the deadpan "confidently misremembering everything" lands
the joke without cruelty or crudeness. Gate verified: 129 characters
(1-180) and 15 words (at most 25), one line, no trailing newline.
"""
import os
from pathlib import Path

LINE = "WARNING: Contains one (1) human. Side effects include overthinking, midnight snacking, and confidently misremembering everything."

def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {out_dir / 'entry.txt'}")

if __name__ == "__main__":
    main()
