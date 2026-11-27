import pathlib, re
ROOT = pathlib.Path.home() / "mnt/FORGE"
OLD = ROOT / "ans_paper_2026_11/sections"
V2 = ROOT / "ans_paper_2026_11"
NEW = V2 / "sections"

class Src:
    """Paragraph blocks of an old section file, fetched by their first characters."""
    def __init__(self, name):
        s = (OLD / name).read_text()
        self.name = name
        self.b = [x.strip("\n") for x in re.split(r"\n[ \t]*\n", s) if x.strip()]
        self.used = set()
    def get(self, prefix, repl=()):
        hits = [i for i, x in enumerate(self.b) if x.startswith(prefix)]
        assert len(hits) == 1, (self.name, prefix, len(hits))
        self.used.add(hits[0])
        t = self.b[hits[0]]
        for old, new in repl:
            assert t.count(old) == 1, (self.name, prefix[:30], old[:50], t.count(old))
            t = t.replace(old, new)
        return t
    def unused(self):
        return [x[:80].replace("\n", " | ") for i, x in enumerate(self.b) if i not in self.used]

def write(name, parts):
    (NEW / name).write_text("\n\n".join(parts) + "\n")
    print("wrote", name, sum(len(p) for p in parts))
