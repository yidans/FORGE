"""Specification space shared by every search method.

A specification is a set of exact admissible term strings that always contains
``edges``.  ``is_compatible`` is the single definition of the compatible space
Omega(G, X); every method (LLM or not) is filtered through it, and a
specification that fails it is never fitted and never charged to the budget.
"""

from __future__ import annotations

import hashlib
import random
import re
from typing import Iterable, Sequence

GW_FAMILIES = ("gwesp", "gwdsp", "gwdegree", "gwidegree", "gwodegree")


def canonical(term: str) -> str:
    return re.sub(r"\s+", "", str(term)).lower().replace("'", '"')


def family(term: str) -> str:
    return canonical(term).split("(", 1)[0]


def attribute(term: str) -> str | None:
    match = re.search(r'\("([^"]+)"', re.sub(r"\s+", "", str(term)).replace("'", '"'))
    return match.group(1) if match else None


def exclusive_group(term: str) -> str | None:
    """Terms in the same group can never co-occur (used to encode the space for TPE)."""
    fam = family(term)
    if fam in GW_FAMILIES:
        return f"gw:{fam}"
    if fam == "nodematch":
        return f"nodematch:{attribute(term)}"
    return None


class Space:
    def __init__(self, admissible: Sequence[str], max_terms: int = 8):
        self.admissible = list(admissible)
        if canonical(self.admissible[0]) != "edges":
            raise ValueError("edges must be the first admissible term")
        self.max_terms = int(max_terms)
        self._exact = {canonical(t): t for t in self.admissible}
        self._index = {canonical(t): i for i, t in enumerate(self.admissible)}
        self.optional = self.admissible[1:]

    # ---- normalisation -------------------------------------------------
    def normalize(self, terms: Iterable[str]) -> tuple[list[str] | None, str | None]:
        """Map free-form terms to exact admissible strings in universe order."""
        seen: dict[str, str] = {}
        for term in terms:
            key = canonical(term)
            if key not in self._exact:
                return None, f"off-menu term: {term}"
            if key in seen:
                return None, f"duplicate term: {term}"
            seen[key] = self._exact[key]
        if "edges" not in seen:
            return None, "edges is required"
        ordered = sorted(seen.values(), key=lambda t: self._index[canonical(t)])
        error = self.incompatibility(ordered)
        return (None, error) if error else (ordered, None)

    def incompatibility(self, terms: Sequence[str]) -> str | None:
        if len(terms) > self.max_terms:
            return f"more than {self.max_terms} terms"
        fams = [family(t) for t in terms]
        if "triangle" in fams:
            return "triangle is excluded"
        for gw in GW_FAMILIES:
            if fams.count(gw) > 1:
                return f"multiple decay values for {gw}"
        # Structurally collinear attribute combinations.
        by_attr: dict[str, set[str]] = {}
        n_match: dict[str, int] = {}
        for t in terms:
            a = attribute(t)
            if a is not None:
                by_attr.setdefault(a, set()).add(family(t))
                if family(t) == "nodematch":
                    n_match[a] = n_match.get(a, 0) + 1
        for a, count in n_match.items():
            if count > 1:
                return f'uniform and differential nodematch on "{a}" are collinear'
        for a, fs in by_attr.items():
            if "nodemix" in fs and fs & {"nodematch", "nodefactor", "nodeifactor", "nodeofactor"}:
                return f'nodemix("{a}") is collinear with nodematch/nodefactor on the same attribute'
            if {"nodecov", "nodeicov", "nodeocov"} <= fs:
                return f'nodecov, nodeicov and nodeocov on "{a}" are collinear'
            if {"nodefactor", "nodeifactor", "nodeofactor"} <= fs:
                return f'nodefactor, nodeifactor and nodeofactor on "{a}" are collinear'
        return None

    def is_compatible(self, terms: Sequence[str]) -> bool:
        return self.normalize(terms)[0] is not None

    def key(self, terms: Sequence[str]) -> str:
        ordered, error = self.normalize(terms)
        if error:
            raise ValueError(error)
        return "|".join(canonical(t) for t in ordered)

    def spec_hash(self, terms: Sequence[str]) -> str:
        return hashlib.sha1(self.key(terms).encode()).hexdigest()[:16]

    # ---- enumeration / sampling -----------------------------------------
    def enumerate(self) -> list[list[str]]:
        """All compatible specifications (use only for small universes)."""
        out: list[list[str]] = []
        opt = self.optional

        def rec(i: int, chosen: list[str]) -> None:
            if len(chosen) + 1 > self.max_terms:
                return
            if i == len(opt):
                spec = ["edges", *chosen]
                if self.incompatibility(spec) is None:
                    out.append(spec)
                return
            rec(i + 1, chosen)
            candidate = [*chosen, opt[i]]
            if self.incompatibility(["edges", *candidate]) is None:
                rec(i + 1, candidate)

        rec(0, [])
        return out

    def random_spec(self, rng: random.Random, max_tries: int = 1000) -> list[str]:
        """Size uniform on 1..max_terms-1 optional terms, then a uniform subset."""
        for _ in range(max_tries):
            k = rng.randint(1, min(self.max_terms - 1, len(self.optional)))
            ordered, error = self.normalize(["edges", *rng.sample(self.optional, k)])
            if not error:
                return ordered
        raise RuntimeError("could not sample a compatible specification")

    def neighbors(self, terms: Sequence[str]) -> list[tuple[dict, list[str]]]:
        """All compatible single add / remove / replace edits of ``terms``."""
        current, error = self.normalize(terms)
        if error:
            raise ValueError(error)
        present = {canonical(t) for t in current}
        absent = [t for t in self.optional if canonical(t) not in present]
        out: list[tuple[dict, list[str]]] = []
        for add in absent:
            cand, err = self.normalize([*current, add])
            if not err:
                out.append(({"edit_type": "add", "term_removed": None, "term_added": add}, cand))
        for rem in current[1:]:
            base = [t for t in current if t != rem]
            cand, err = self.normalize(base)
            if not err:
                out.append(({"edit_type": "remove", "term_removed": rem, "term_added": None}, cand))
            for add in absent:
                cand, err = self.normalize([*base, add])
                if not err:
                    out.append(({"edit_type": "replace", "term_removed": rem, "term_added": add}, cand))
        return out

    def apply_edit(self, edit: dict, terms: Sequence[str]) -> tuple[list[str] | None, str | None]:
        current, error = self.normalize(terms)
        if error:
            return None, error
        kind = str(edit.get("edit_type") or "").lower()
        rem_raw, add_raw = edit.get("term_removed"), edit.get("term_added")
        rem = self._exact.get(canonical(rem_raw)) if rem_raw else None
        add = self._exact.get(canonical(add_raw)) if add_raw else None
        present = {canonical(t) for t in current}
        if kind == "add":
            if add is None or canonical(add) in present:
                return None, "added term is off-menu or already present"
            cand = [*current, add]
        elif kind == "remove":
            if rem is None or canonical(rem) == "edges" or canonical(rem) not in present:
                return None, "removed term is absent, off-menu, or edges"
            cand = [t for t in current if t != rem]
        elif kind == "replace":
            if rem is None or add is None or canonical(rem) == "edges" or canonical(rem) not in present:
                return None, "replacement endpoints are invalid"
            if canonical(add) in present:
                return None, "replacement would duplicate an existing term"
            cand = [add if t == rem else t for t in current]
        else:
            return None, "edit_type must be add, remove, or replace"
        return self.normalize(cand)
