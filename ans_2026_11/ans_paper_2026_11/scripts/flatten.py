#!/usr/bin/env python3
"""Merge a manuscript file and everything it \\input{}s into one file.

  python3 scripts/flatten.py main.tex Forge_ANS.tex        (single-file manuscript, Springer Nature class)
  python3 scripts/flatten.py preview.tex OUT/main.tex      (article-class version, the main.tex of the Overleaf package)

Run from ans_paper_2026_11/. Add --strip-comments to drop full-line %% notes (used for the submission and Overleaf files).  The content of each \\input file replaces the command, as in the earlier exports.
"""
import re, sys
from pathlib import Path


def expand(text, root):
    def repl(m):
        p = root / (m.group(1) if m.group(1).endswith(".tex") else m.group(1) + ".tex")
        return expand(p.read_text(), root).rstrip("\n")
    return re.sub(r"\\input\{([^}]+)\}", repl, text)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    src, dst = Path(args[0]), Path(args[1])
    out = expand(src.read_text(), src.resolve().parent)
    if "--strip-comments" in sys.argv:   # drop full-line %% notes (internal remarks) from the exported file
        out = re.sub(r"(?m)^%%.*\n", "", out)
    assert "\\input{" not in out
    dst.write_text(out)
    print(f"{dst}: {len(out)} characters")
