#!/usr/bin/env python3
"""Cached, deterministic evaluation of one ERGM specification.

evaluate(network, terms, namespace) is a pure function of its arguments under a
fixed protocol: seeds are derived from (network, specification, namespace), so
every search method sees the same value for the same specification and results
are shared through an on-disk cache.

namespace "search": one fit seed + one 100-simulation GOF seed set (S_search).
namespace "eval":   an independent refit + five disjoint GOF seed sets (S_eval).
"""

from __future__ import annotations

import hashlib
import json
import math
import os
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path
from typing import Any, Sequence

sys.path.insert(0, str(Path(__file__).resolve().parent))
from space import Space  # noqa: E402

EXP = Path(__file__).resolve().parents[1]
CONFIG = json.loads((EXP / "config.json").read_text())


def _deep_merge(base: dict, extra: dict) -> dict:
    for k, v in extra.items():
        if isinstance(v, dict) and isinstance(base.get(k), dict):
            _deep_merge(base[k], v)
        else:
            base[k] = v
    return base


if os.environ.get("FORGE_CONFIG_OVERRIDE"):  # calibration runs only; must carry its own protocol_id
    _deep_merge(CONFIG, json.loads(os.environ["FORGE_CONFIG_OVERRIDE"]))


def class_config(network: str) -> dict:
    """Protocol settings for a network: global values plus its size-class overrides."""
    cls = CONFIG["networks"].get(network, {}).get("class", "small")
    merged = json.loads(json.dumps({k: CONFIG[k] for k in ("sa", "density", "gof")}))
    return _deep_merge(merged, (CONFIG.get("class_overrides") or {}).get(cls, {}))
WORKER = EXP / "code" / "eval_spec.R"
CACHE = Path(os.environ.get("FORGE_CACHE", EXP / "cache")) / CONFIG["protocol_id"]

_contexts: dict[str, dict] = {}
_spaces: dict[str, Space] = {}


def context(network: str) -> dict:
    if network not in _contexts:
        _contexts[network] = json.loads((EXP / "data" / "contexts" / f"{network}.json").read_text())
    return _contexts[network]


def space(network: str) -> Space:
    if network not in _spaces:
        _spaces[network] = Space(context(network)["admissible_terms"], CONFIG["max_terms"])
    return _spaces[network]


def network_rds(network: str) -> Path:
    return EXP / "data" / "networks" / f"{network}.rds"


def atomic_json(path: Path, value: Any) -> None:
    tmp = path.with_suffix(path.suffix + f".tmp{os.getpid()}")
    tmp.write_text(json.dumps(value))
    os.replace(tmp, path)


# ------------------------------------------------------------------ seeds
def seeds(network: str, spec_hash: str, namespace: str) -> dict:
    if network in CONFIG["networks"]:
        idx = int(CONFIG["networks"][network]["index"])
    else:  # unregistered (synthetic) networks: a stable index derived from the network name
        idx = 100 + int(hashlib.sha1(network.encode()).hexdigest()[:8], 16) % 10_000
    block = CONFIG["seed_base"] + idx * 100_000 + (0 if namespace == "search" else 50_000_000)
    fit_seed = block + int(spec_hash, 16) % 50_000
    if namespace == "search":
        gof = [block + 90_002]
    else:
        gof = [block + 90_010 + j for j in range(int(CONFIG["gof"]["eval_seed_sets"]))]
    return {"fit": fit_seed, "density": block + 90_001, "gof": gof}


# ------------------------------------------------------------------ metric
def gof_metrics(components: dict, eps: float | None = None) -> dict:
    """Summaries of standardized GOF residuals for one simulation set.

    z_k = (obs_k - mean_k) / sqrt(sd_k^2 + eps^2).  eps > 0 keeps bins with zero
    simulated variance in the score instead of dropping them.  ``q_legacy``
    reproduces the earlier rule (raw sd, non-finite residuals dropped).
    """
    eps = float(CONFIG["metric"]["sd_regularizer"]) if eps is None else float(eps)
    z: list[float] = []
    legacy: list[float] = []
    zero_sd_mismatch = 0
    worst = (0.0, None)
    for comp, block in components.items():
        for label, obs, mean, sd in zip(block["labels"], block["obs"], block["mean"], block["sd"]):
            diff = float(obs) - float(mean)
            sd = float(sd)
            value = diff / math.sqrt(sd * sd + eps * eps)
            z.append(value)
            if abs(value) > abs(worst[0]):
                worst = (value, f"{comp}/{label}")
            if sd > 0:
                legacy.append(diff / sd)
            elif diff != 0:
                zero_sd_mismatch += 1
    if not z:
        return {"q": None}
    az = sorted(abs(v) for v in z)
    return {
        "q": az[-1],
        "rms": math.sqrt(sum(v * v for v in z) / len(z)),
        "q95": az[min(len(az) - 1, int(math.ceil(0.95 * len(az))) - 1)],
        "n_bins": len(z),
        "worst_bin": worst[1],
        "zero_sd_mismatch_bins": zero_sd_mismatch,
        "q_legacy": max((abs(v) for v in legacy), default=None),
    }


def residual_table(components: dict, top: int = 12, eps: float | None = None) -> list[dict]:
    eps = float(CONFIG["metric"]["sd_regularizer"]) if eps is None else float(eps)
    rows = []
    for comp, block in components.items():
        for label, obs, mean, sd in zip(block["labels"], block["obs"], block["mean"], block["sd"]):
            zval = (float(obs) - float(mean)) / math.sqrt(float(sd) ** 2 + eps * eps)
            rows.append({"component": comp, "statistic": label, "observed": obs, "simulated_mean": mean,
                         "simulated_sd": sd, "z": zval})
    rows.sort(key=lambda r: -abs(r["z"]))
    return rows[:top]


# ------------------------------------------------------------------ summary
def summarize(result: dict | None, process: dict) -> dict:
    out: dict[str, Any] = {
        "status": None, "eligible": False, "q": None, "runtime_seconds": process.get("runtime_seconds"),
        "terms": (result or {}).get("terms"),
    }
    if process.get("timed_out"):
        out["status"] = "TIMEOUT"
        out["stage_reached"] = (result or {}).get("stage")
    elif result is None:
        out["status"] = "CRASH"
    else:
        stage = result.get("stage")
        out["status"] = {
            "init_error": "FIT_FAIL", "fit_failed": "FIT_FAIL", "density_sim_failed": "SIM_FAIL",
            "density_reject": "DENSITY_REJECT", "density_runaway": "DENSITY_RUNAWAY", "done": "OK",
        }.get(stage, "CRASH")
        out["error"] = result.get("error")
    if result:
        fit = result.get("fit") or {}
        out["max_abs_t"] = fit.get("max_abs_t")
        exact = bool(fit.get("dyad_independent")) and bool(fit.get("converged"))
        t = out["max_abs_t"]
        # eligibility always uses the search criterion (0.3); the strict one (0.1) is reported for final models
        out["converged"] = exact or (t is not None and t <= float(CONFIG["sa"]["convergence_t_ratio_threshold"]))
        out["converged_strict"] = exact or (t is not None and t <= float(CONFIG["eval"]["convergence_t_ratio_threshold_strict"]))
        out["sa_runs"] = len(fit.get("sa_runs") or [])
        out["dyad_independent"] = fit.get("dyad_independent")
        out["coefficients"] = fit.get("coefficients")
        out["standard_errors"] = fit.get("standard_errors")
        out["pbic"] = result.get("pbic")
        lik = result.get("likelihood") or {}
        out["loglik"], out["bic"], out["aic"] = lik.get("loglik"), lik.get("bic"), lik.get("aic")
        out["n_parameters"] = (result.get("fit") or {}).get("n_parameters")
        den = result.get("density") or {}
        out["density_abs_rel_error"] = den.get("abs_relative_error")
        out["timing"] = result.get("timing")
    if out["status"] == "OK":
        sets = [g for g in result.get("gof", []) if g.get("ok") and g.get("components")]
        metrics = [gof_metrics(g["components"]) for g in sets]
        metrics = [m for m in metrics if m.get("q") is not None]
        if not metrics:
            out["status"] = "GOF_FAIL"
        else:
            out["gof_sets"] = metrics
            for key in ("q", "rms", "q95", "q_legacy"):
                values = [m[key] for m in metrics if m.get(key) is not None]
                out[key] = sum(values) / len(values) if values else None
            out["n_bins"] = metrics[0]["n_bins"]
            out["worst_bin"] = metrics[0]["worst_bin"]
            out["zero_sd_mismatch_bins"] = metrics[0]["zero_sd_mismatch_bins"]
            out["eligible"] = bool(out.get("converged")) or not CONFIG.get("require_convergence", True)
            if not out["eligible"]:
                out["status"] = "NOT_CONVERGED"
            pvals = [g["calibration"]["p_value"] for g in sets if g.get("calibration")]
            out["gof_p_values"] = pvals
            out["gof_p"] = sorted(pvals)[len(pvals) // 2] if pvals else None   # median over simulation sets
            out["adequate"] = bool(out["eligible"] and out["gof_p"] is not None
                                   and out["gof_p"] >= float(CONFIG["metric"]["adequacy_alpha"]))
    return out


def rank_key(r: dict) -> tuple:
    """Total order on evaluated models; smaller is better.

    Tier 0: adequate models (GOF test not rejected), ordered by BIC.
    Tier 1: eligible but inadequate models, ordered by max |z|.
    Tier 2: ineligible models.
    """
    if not r.get("eligible"):
        return (2, 0.0, 0)
    n_terms = len(r.get("terms") or [])
    if r.get("adequate") and r.get("bic") is not None:
        return (0, float(r["bic"]), n_terms)
    return (1, float(r["q"]), n_terms)


# ------------------------------------------------------------------ evaluation
def cell_dir(network: str, spec_hash: str, namespace: str) -> Path:
    return CACHE / namespace / network / spec_hash


def load_cell(network: str, terms: Sequence[str], namespace: str = "search") -> tuple[dict | None, dict | None]:
    d = cell_dir(network, space(network).spec_hash(terms), namespace)
    if not (d / "process.json").exists():
        return None, None
    process = json.loads((d / "process.json").read_text())
    result = json.loads((d / "result.json").read_text()) if (d / "result.json").exists() else None
    return result, process


def evaluate(network: str, terms: Sequence[str], namespace: str = "search", wait: bool = True) -> dict:
    sp = space(network)
    ordered, error = sp.normalize(terms)
    if error:
        raise ValueError(f"incompatible specification: {error}")
    h = sp.spec_hash(ordered)
    d = cell_dir(network, h, namespace)
    done = d / "process.json"
    if done.exists():
        result, process = load_cell(network, ordered, namespace)
        return {**summarize(result, process), "spec_hash": h, "cached": True}

    cls = CONFIG["networks"].get(network, {}).get("class", "small")
    timeout = float(CONFIG["timeout_seconds"][cls])
    d.mkdir(parents=True, exist_ok=True)
    lock = d / "lock"
    while True:
        try:
            lock.mkdir()
            break
        except FileExistsError:
            if done.exists():
                result, process = load_cell(network, ordered, namespace)
                return {**summarize(result, process), "spec_hash": h, "cached": True}
            if time.time() - lock.stat().st_mtime > timeout * (int(CONFIG["gof"]["eval_seed_sets"]) if namespace == "eval" else 1) + 120:
                shutil.rmtree(lock, ignore_errors=True)  # stale lock from a dead worker
                continue
            if not wait:
                return {"status": "IN_PROGRESS", "spec_hash": h}
            time.sleep(1.0)

    if done.exists():  # another worker finished between our check and taking the lock
        shutil.rmtree(lock, ignore_errors=True)
        result, process = load_cell(network, ordered, namespace)
        return {**summarize(result, process), "spec_hash": h, "cached": True}
    try:
        s = seeds(network, h, namespace)
        cc = class_config(network)
        if namespace == "eval":   # final models: try harder and record the stricter criterion
            cc["sa"]["convergence_t_ratio_threshold"] = CONFIG["eval"]["convergence_t_ratio_threshold_strict"]
            cc["sa"]["max_restarts"] = CONFIG["eval"]["max_restarts"]
        inp = {
            "network": network, "namespace": namespace, "terms": ordered,
            "network_rds": str(network_rds(network)), "fit_seed": s["fit"], "sa": cc["sa"],
            "density": {**cc["density"], "seed": s["density"]},
            "gof": {"nsim": cc["gof"]["nsim"], "burnin": cc["gof"]["burnin"],
                    "interval": cc["gof"]["interval"], "seeds": s["gof"],
                    "sd_regularizer": CONFIG["metric"]["sd_regularizer"]},
            "compute_bic": bool((CONFIG.get("class_compute_bic") or {}).get(cls, CONFIG.get("compute_bic", True))),
            "compute_pbic": CONFIG["compute_pbic"],
        }
        if CONFIG.get("density_guard"):   # evaluation version S_eval-L only
            inp["density_guard"] = CONFIG["density_guard"]
        for stale in ("result.json", "gof_sims.rds"):
            (d / stale).unlink(missing_ok=True)
        atomic_json(d / "input.json", inp)
        started = time.time()
        timed_out = False
        with (d / "stdout.log").open("wb") as log:
            proc = subprocess.Popen(["Rscript", "--vanilla", str(WORKER), str(d / "input.json"), str(d)],
                                    stdout=log, stderr=subprocess.STDOUT, start_new_session=True)
            try:
                proc.wait(timeout=timeout * (len(s["gof"]) if namespace == "eval" else 1))
            except subprocess.TimeoutExpired:
                timed_out = True
                os.killpg(proc.pid, signal.SIGTERM)
                try:
                    proc.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    os.killpg(proc.pid, signal.SIGKILL)
                    proc.wait()
        process = {"returncode": proc.returncode, "timed_out": timed_out,
                   "runtime_seconds": time.time() - started, "timeout_seconds": timeout}
        atomic_json(done, process)
    finally:
        shutil.rmtree(lock, ignore_errors=True)
    result, process = load_cell(network, ordered, namespace)
    return {**summarize(result, process), "spec_hash": h, "cached": False}


if __name__ == "__main__":
    net = sys.argv[1]
    spec = [t.strip() for t in sys.argv[2].split(" + ")]
    ns = sys.argv[3] if len(sys.argv) > 3 else "search"
    out = evaluate(net, spec, ns)
    out.pop("coefficients", None), out.pop("standard_errors", None)
    print(json.dumps(out, indent=1))
