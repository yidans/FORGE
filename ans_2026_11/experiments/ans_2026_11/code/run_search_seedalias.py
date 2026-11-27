#!/usr/bin/env python3
"""Search on the anonymized networks with the seeds of the original networks (PROTOCOL change log 2026-11-15, RQ5).

  run_search_seedalias.py --networks anon_faux_dixon,... --methods forge3 --reps 5 --budget 12 --workers 25 --tag anonseed

Same arguments as run_search.py, which this script calls.  No file of the frozen pipeline is changed (forge_eval.py,
methods.py, run_search.py, space.py stay byte-identical); the two places where a seed is derived from the network name
are replaced in memory, for the anonymized networks listed in data/anon_map.json only:

  forge_eval.seeds(network, spec_hash, namespace)   fit, density and GOF seeds.  For an anonymized network the seeds
      are those of the original network and of the same specification written with the original attribute names.
  run_search.job_seed(network, method, rep)         the per-run seed of the search method (not used by Forge's own
      proposals, which come from the LLM, but aliased too so that nothing depends on the new name).

With this, a specification fitted on the anonymized network gets exactly the seeds it gets on the original network.
The first anonymized runs (tag anon) used seeds derived from the anonymized name; their cache cells must not be
reused, so this script refuses to run unless FORGE_CACHE points to a cache of its own (path containing "anonseed").
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_eval as fe
import run_search
from space import Space

MAP = json.loads((fe.EXP / "data" / "anon_map.json").read_text())
TERMS: dict[str, list[str]] = {}          # spec_hash -> ordered terms, filled whenever a specification is hashed

_spec_hash, _seeds, _job_seed = Space.spec_hash, fe.seeds, run_search.job_seed


def spec_hash(self, terms):
    h = _spec_hash(self, terms)
    TERMS[h] = self.normalize(terms)[0]
    return h


def original_identity(network, h):
    """(original network, hash of the same specification in the original network's library)."""
    m = MAP[network]
    terms = TERMS[h]
    back = []
    for t in terms:
        for old, new in m["attributes"].items():
            t = t.replace(f'"{new}"', f'"{old}"')
        back.append(t)
    sp = fe.space(m["original"])
    ordered, err = sp.normalize(back)
    assert not err and ordered == back, (network, terms, back, err)        # same library order on both sides
    return m["original"], _spec_hash(sp, back)


def seeds(network, h, namespace):
    if network in MAP:
        network, h = original_identity(network, h)
    return _seeds(network, h, namespace)


def job_seed(network, method, rep):
    return _job_seed(MAP[network]["original"] if network in MAP else network, method, rep)


def install():
    assert "anonseed" in str(fe.CACHE), f"FORGE_CACHE must be a separate cache for this run, got {fe.CACHE}"
    Space.spec_hash = spec_hash
    fe.seeds = seeds
    run_search.job_seed = job_seed


if __name__ == "__main__":
    install()
    run_search.main()
