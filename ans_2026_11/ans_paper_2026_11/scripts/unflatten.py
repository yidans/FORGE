#!/usr/bin/env python3
"""Split an author-edited single-file Overleaf main.tex (= flatten of preview.tex with --strip-comments)
back into preview.tex, sections/*.tex and tables/*.tex.  Leading %% comment lines of each existing
file are kept.  Writes only if flatten(preview.tex) reproduces the input exactly.

  python3 scripts/unflatten.py AUTHOR_MAIN.tex [--dry-run]      (run from ans_paper_2026_11/)
"""
import re, sys
from pathlib import Path

sys.path.insert(0, "scripts")
from flatten import expand  # noqa: E402

SECTIONS = [  # (file, anchor at which its text starts in the flattened file)
    ("introduction", "\\section{Introduction}"),
    ("background", "\\section{Background and related work}"),
    ("framework", ("\\section{The Forge framework}", "\\section{The \\textsc{Forge} framework}")),
    ("design", "\\section{Experimental design}"),
    ("results", "\\section{Results}"),
    ("discussion", "\\section{Discussion}"),
    ("declarations", "\\backmatter"),
]
END = "\\bibliography"


def lead_comments(p):
    if not p.exists():
        return ""
    out = []
    for line in p.read_text().split("\n"):
        if line.startswith("%%"):
            out.append(line)
        else:
            break
    return "".join(l + "\n" for l in out)


def strip_c(s):
    return re.sub(r"(?m)^%%.*\n", "", s)


def main():
    src = Path(sys.argv[1]).read_text()
    dry = "--dry-run" in sys.argv
    new = {}

    # two layouts: article preview (\\begin{abstract} ... \\end{abstract}) or sn-jnl main.tex (\\abstract{...})
    if "\\begin{abstract}\n" in src:
        base = Path("preview.tex")
        a0 = src.index("\\begin{abstract}\n") + len("\\begin{abstract}\n")
        a1 = src.index("\n\\end{abstract}")
    else:
        base = Path("main.tex")
        a0 = src.index("\\abstract{") + len("\\abstract{")
        a1 = src.index("\n", a0) - 1
        assert src[a1] == "}", "abstract must be one line ending in }"
    new["sections/abstract.tex"] = src[a0:a1] + "\n"
    pos, start = [], a1
    for _, anchor in SECTIONS + [(None, END)]:
        alts = anchor if isinstance(anchor, tuple) else (anchor,)
        hits = [src.find(a, start) for a in alts]
        hits = [h for h in hits if h >= 0]
        if not hits:
            raise ValueError(f"anchor not found: {alts}")
        start = min(hits)
        pos.append(start)
    assert src[a1:pos[0]].count("\\section") == 0
    head = lead_comments(base) + src[:a0] + "\\input{sections/abstract}" + src[a1:pos[0]]
    for i, (n, _) in enumerate(SECTIONS):
        chunk = src[pos[i]:pos[i + 1]]
        head += "\\input{sections/" + n + "}" + chunk[len(chunk.rstrip("\n")):]
    head += src[pos[-1]:]
    # keep the existing base file (and its %% comments) when only comments would differ
    if strip_c(head) != strip_c(base.read_text()):
        new[str(base)] = head
        print(f"note: {base} preamble/back matter changed; its interior %% comments are not kept")

    for i, (name, _) in enumerate(SECTIONS):
        body = src[pos[i]:pos[i + 1]].rstrip("\n")
        old = Path(f"sections/{name}.tex")
        # tables that the old section file \input s
        for t in re.findall(r"\\input\{(tables/[^}]+)\}", old.read_text()):
            tp = Path(t + ".tex")
            label = re.search(r"\\label\{(tab:[^}]+)\}", tp.read_text()).group(1)
            li = body.index("\\label{" + label + "}")
            b0 = body.rindex("\\begin{table}", 0, li)
            b1 = body.index("\\end{table}", li) + len("\\end{table}")
            new[str(tp)] = lead_comments(tp) + body[b0:b1] + "\n"
            body = body[:b0] + "\\input{" + t + "}" + body[b1:]
        new[f"sections/{name}.tex"] = lead_comments(old) + body + "\n"

    # verify: flatten with the new files reproduces the author's file
    def reader(p):
        return new.get(str(p), None)

    def expand_new(text):
        def repl(m):
            f = m.group(1) if m.group(1).endswith(".tex") else m.group(1) + ".tex"
            t = new.get(f) or Path(f).read_text()
            return expand_new(t).rstrip("\n")
        return re.sub(r"\\input\{([^}]+)\}", repl, text)

    rebuilt = strip_c(expand_new(new.get(str(base)) or base.read_text()))
    ok = rebuilt == src or rebuilt.rstrip("\n") == src.rstrip("\n")
    if not ok:
        import difflib
        d = list(difflib.unified_diff(src.split("\n"), rebuilt.split("\n"), lineterm="", n=1))
        print("\n".join(d[:40]))
        sys.exit("rebuild differs; nothing written")
    changed = [f for f, s in new.items() if not Path(f).exists() or Path(f).read_text() != s]
    print("identical rebuild; changed files:", ", ".join(changed) or "none")
    if not dry:
        for f in changed:
            Path(f).write_text(new[f])


if __name__ == "__main__":
    main()
