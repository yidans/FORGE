#!/usr/bin/env python3
"""Anonymized copies of the five RQ4 networks (PROTOCOL change log 2026-11-15, RQ5).

Forge is not changed; only what it is shown changes.  For each network this writes
  data/contexts/anon_<name>.json   the description given to the LLM, with every identifying string replaced
  data/anon_map.json               the mapping back to the original names (never shown to the LLM)
and code/make_anon.R then writes data/networks/anon_<name>.rds and checks that every term has the same statistic.

Rules:
  dataset name          -> network_<5 digits>
  domain description    -> the neutral sentence of the synthetic "neu" condition, without the word "synthetic"
  attribute names       -> attr1, attr2, ... (original order)
  categorical levels    -> 1, 2, ... in the sorted order of the original labels (numeric labels sort as numbers)
  numeric attributes    -> standardized (mean 0, sd 1)
  field_audit           -> removed (Faux Magnolia's named its source, "ergm::faux.magnolia.high")
Unchanged: node and edge counts, every structural statistic, level counts and mixing statistics, the term library and
its order.  These are the evidence Forge works from and cannot be hidden.
"""
import hashlib, json, re, sys
from pathlib import Path

EXP = Path(__file__).resolve().parents[1]
NETS = ["lazega_partners", "faux_mesa", "faux_magnolia", "faux_dixon", "faux_desert"]
WORD = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six"}
FORBIDDEN = ["faux", "ergm", "lazega", "student", "school", "law", "partner", "friend", "grade", "race", "sex", "gender",
             "office", "practice", "years", "age", "hisp", "white", "black", "natam", "asian", "magnolia", "mesa", "dixon",
             "desert", "firm", "litigation", "corporate", "synthetic"]


def level_map(levels):
    numeric = all(re.fullmatch(r"-?\d+(\.\d+)?", l) for l in levels)
    ordered = sorted(levels, key=float) if numeric else sorted(levels)
    return {l: str(i + 1) for i, l in enumerate(ordered)}


def anonymize(name):
    ctx = json.loads((EXP / "data" / "contexts" / f"{name}.json").read_text())
    attrs = list(ctx["attributes"]["usable_node_covariates"])
    assert not ctx["attributes"]["usable_edge_covariates"] and set(attrs) == set(ctx["attributes"]["node"])
    amap = {a: f"attr{i + 1}" for i, a in enumerate(attrs)}
    lmap, numeric = {}, {}
    node = {}
    for a in attrs:
        info = json.loads(json.dumps(ctx["attributes"]["node"][a]))
        if info["type"] == "categorical":
            lm = lmap[a] = level_map([l["level"] for l in info["levels"]])
            for l in info["levels"]:
                l["level"] = lm[l["level"]]
            cm = info.get("compact_mixing")
            if cm:
                for k in ("retained_levels", "row_levels", "column_levels"):
                    cm[k] = [lm[x] for x in cm[k]]
        else:
            mean, sd = info["mean"], info["sd"]
            numeric[a] = {"mean": mean, "sd": sd}
            for k in ("min", "median", "max"):
                info[k] = (info[k] - mean) / sd
            info["mean"], info["sd"] = 0.0, 1.0
        node[amap[a]] = info
    cat = [amap[a] for a in attrs if a in lmap]
    num = [amap[a] for a in attrs if a in numeric]
    parts = [f"{WORD[len(cat)]} categorical label{'s' if len(cat) > 1 else ''} ({', '.join(cat)})"] if cat else []
    if num:
        parts.append(f"{WORD[len(num)]} numeric attribute{'s' if len(num) > 1 else ''} ({', '.join(num)})")
    edge = ("a directed edge represents a binary relation from one actor to another" if ctx["basic"]["directed"]
            else "an undirected edge represents a binary relation between two actors")
    desc = (f"Nodes are actors and {edge}. Each actor has {' and '.join(parts)}. "
            "Only graph-derived evidence and the displayed actor attributes are supplied.")

    def rename_term(t):
        for a, b in amap.items():
            t = t.replace(f'"{a}"', f'"{b}"')
        return t
    new_attrs = {"usable_node_covariates": [amap[a] for a in attrs], "usable_edge_covariates": [],
                 "excluded_nonstructural_fields": ctx["attributes"]["excluded_nonstructural_fields"], "node": node}
    if "ordinal_attributes" in ctx["attributes"]:
        new_attrs["ordinal_attributes"] = [amap[a] for a in ctx["attributes"]["ordinal_attributes"]]
    unknown = set(ctx["attributes"]) - {"usable_node_covariates", "usable_edge_covariates", "excluded_nonstructural_fields",
                                        "node", "ordinal_attributes", "field_audit"}
    assert not unknown and not ctx["attributes"]["excluded_nonstructural_fields"], unknown
    anon_name = f"anon_{name}"
    out = {"schema_version": ctx["schema_version"],
           "dataset": "network_%05d" % (int(hashlib.sha1(anon_name.encode()).hexdigest()[:8], 16) % 100000),
           "role": "anonymized", "domain_description": desc, "basic": ctx["basic"], "structural": ctx["structural"],
           "attributes": new_attrs, "admissible_terms": [rename_term(t) for t in ctx["admissible_terms"]],
           "library_version": ctx.get("library_version")}
    assert set(ctx) <= {"schema_version", "dataset", "role", "domain_description", "basic", "structural", "attributes",
                        "admissible_terms", "library_version"}, set(ctx)
    text = json.dumps(out, indent=2)
    hits = [w for w in FORBIDDEN if re.search(r"(?<![a-z])" + w + r"(?![a-z])", text.lower())]
    assert not hits, (name, hits)
    (EXP / "data" / "contexts" / f"{anon_name}.json").write_text(text + "\n")
    return anon_name, {"original": name, "dataset": out["dataset"], "attributes": amap, "levels": lmap, "standardized": numeric}


def main():
    mapping = dict(anonymize(n) for n in NETS)
    (EXP / "data" / "anon_map.json").write_text(json.dumps(mapping, indent=2) + "\n")
    # the Stage I prompt exactly as Forge builds it must not contain an identifying word either
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import forge_eval as fe, methods
    for anon_name, m in mapping.items():
        prompt = "\n".join(x["content"] for x in methods.stage1_messages(fe.context(anon_name), 1, 3)).lower()
        ctx_part = prompt[prompt.index("dataset:"):]
        # "ergm" is part of the fixed prompt wording ("Admissible exact ERGM terms"), so it is not checked here
        hits = [w for w in FORBIDDEN + [m["original"]] if w != "ergm" and re.search(r"(?<![a-z])" + w + r"(?![a-z])", ctx_part)]
        assert not hits, (anon_name, hits)
        print(f"{anon_name:22s} dataset={m['dataset']} attrs={m['attributes']} standardized={list(m['standardized'])}")
        print("   ", fe.context(anon_name)["domain_description"])


if __name__ == "__main__":
    main()
