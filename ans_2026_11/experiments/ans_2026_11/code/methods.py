"""Search methods. All of them share one evaluator, one budget counter and one acceptance rule.

Budget unit: one *attempted fit* of a specification not yet evaluated in this run
(failed fits, non-converged fits and density rejections are all charged).
Incompatible or repeated proposals are never fitted and never charged.
The reported model after b fits is the eligible specification with the lowest
q(M) among the first b fits (ties: fewer terms, then earlier).
"""

from __future__ import annotations

import json
import math
import random
import sys
import time
from pathlib import Path
from typing import Any, Callable, Sequence

sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_eval as fe  # noqa: E402
import llm  # noqa: E402


class BudgetExhausted(Exception):
    pass


class Run:
    def __init__(self, network: str, method: str, rep: int, budget: int, out_dir: Path, context: dict | None = None):
        self.network, self.method, self.rep, self.budget = network, method, rep, int(budget)
        self.space = fe.space(network)
        self.context = context or fe.context(network)
        self.out_dir = out_dir
        out_dir.mkdir(parents=True, exist_ok=True)
        self.steps: list[dict] = []
        self.seen: dict[str, dict] = {}
        self.best: dict | None = None
        self.llm_calls = 0
        self.llm_cost = 0.0
        self.llm_tokens = 0
        self.notes: list[str] = []
        self.started = time.time()

    @property
    def n_fits(self) -> int:
        return len(self.steps)

    def remaining(self) -> int:
        return self.budget - self.n_fits

    def tried(self, terms: Sequence[str]) -> bool:
        return self.space.key(terms) in self.seen

    def eval(self, terms: Sequence[str], origin: str, extra: dict | None = None) -> dict:
        key = self.space.key(terms)
        if key in self.seen:
            return self.seen[key]
        if self.n_fits >= self.budget:
            raise BudgetExhausted
        r = fe.evaluate(self.network, terms)
        step = {
            "fit": self.n_fits + 1, "origin": origin, "terms": r.get("terms") or list(terms),
            "spec_hash": r.get("spec_hash"), "status": r["status"], "eligible": bool(r["eligible"]),
            "q": r.get("q"), "rms": r.get("rms"), "q95": r.get("q95"), "pbic": r.get("pbic"),
            "bic": r.get("bic"), "gof_p": r.get("gof_p"), "adequate": bool(r.get("adequate")),
            "max_abs_t": r.get("max_abs_t"), "density_abs_rel_error": r.get("density_abs_rel_error"),
            "eval_seconds": r.get("runtime_seconds"), **(extra or {}),
        }
        if step["eligible"] and (self.best is None or self._better(step, self.best)):
            self.best = step
        step["best_q"] = self.best["q"] if self.best else None
        step["best_bic"] = self.best["bic"] if self.best else None
        step["best_adequate"] = self.best["adequate"] if self.best else None
        step["best_hash"] = self.best["spec_hash"] if self.best else None
        self.steps.append(step)
        self.seen[key] = step
        with (self.out_dir / "trajectory.jsonl").open("a") as fh:
            fh.write(json.dumps(step) + "\n")
        return step

    @staticmethod
    def _better(a: dict, b: dict) -> bool:
        """Adequate beats inadequate; adequate models compare by BIC, inadequate ones by max |z|."""
        return fe.rank_key(a) < fe.rank_key(b)

    def finish(self, status: str = "OK") -> dict:
        summary = {
            "network": self.network, "method": self.method, "rep": self.rep, "budget": self.budget,
            "status": status, "n_fits": self.n_fits, "best": self.best,
            "llm_calls": self.llm_calls, "llm_cost_usd": self.llm_cost, "llm_tokens": self.llm_tokens,
            "notes": self.notes, "wall_seconds": time.time() - self.started,
            "fit_seconds": sum(s.get("eval_seconds") or 0 for s in self.steps),
        }
        (self.out_dir / "summary.json").write_text(json.dumps(summary, indent=1))
        return summary

    def chat(self, messages: list[dict], tag: str) -> dict:
        self.llm_calls += 1
        rec = llm.chat_json(messages, self.out_dir / "llm_calls" / f"{self.llm_calls:03d}_{tag}.json",
                            seed=1000 * self.rep + self.llm_calls)
        self.llm_cost += float(rec["usage"].get("cost_usd") or 0)
        self.llm_tokens += int(rec["usage"].get("total_tokens") or 0)
        return rec


# =====================================================================
# Non-LLM proposal mechanisms
# =====================================================================
def random_search(run: Run, rng: random.Random) -> None:
    misses = 0
    while run.remaining() > 0 and misses < 2000:
        spec = run.space.random_spec(rng)
        if run.tried(spec):
            misses += 1
            continue
        run.eval(spec, "random")


def random_starts(run: Run, rng: random.Random, n: int = 3) -> list[list[str]]:
    starts: list[list[str]] = []
    keys: set[str] = set()
    while len(starts) < n:
        spec = run.space.random_spec(rng)
        if run.space.key(spec) not in keys:
            keys.add(run.space.key(spec))
            starts.append(spec)
    return starts


def evaluate_starts(run: Run, starts: Sequence[Sequence[str]], origin: str) -> dict:
    """Stage II: fit every start and return the best eligible one (edges-only fallback)."""
    for i, spec in enumerate(starts, 1):
        run.eval(spec, f"{origin}{i}")
    if run.best is None:
        run.notes.append("no eligible starting candidate; fell back to edges-only")
        run.eval(["edges"], "fallback_edges")
    if run.best is None:
        raise RuntimeError("edges-only model is not eligible")
    return run.best


def random_edit_refinement(run: Run, rng: random.Random) -> None:
    """Stage III with uniformly random single edits; same acceptance rule as Forge."""
    while run.remaining() > 0:
        incumbent = run.best
        options = [(e, s) for e, s in run.space.neighbors(incumbent["terms"]) if not run.tried(s)]
        if not options:
            run.notes.append("neighbourhood exhausted")
            return
        edit, spec = rng.choice(options)
        run.eval(spec, "random_edit", {"edit": edit})


def stepwise_forward(run: Run, rng: random.Random) -> None:
    """Steepest-descent forward selection on q(M), starting from edges-only."""
    run.eval(["edges"], "start_edges")
    incumbent = run.best
    while incumbent is not None and len(incumbent["terms"]) < run.space.max_terms:
        adds = [(e, s) for e, s in run.space.neighbors(incumbent["terms"]) if e["edit_type"] == "add"]
        rng.shuffle(adds)
        for edit, spec in adds:
            run.eval(spec, "stepwise_add", {"edit": edit})
        if run.best is incumbent:
            run.notes.append(f"stepwise terminated after {run.n_fits} fits")
            return
        incumbent = run.best


def tpe_value(step: dict) -> float:
    """Scalar with the same ordering as fe.rank_key (TPE only uses the ordering)."""
    tier, value, _ = fe.rank_key(step)
    if tier == 0:
        return value - 1e7            # adequate: BIC, below every inadequate value
    if tier == 1:
        return math.log10(max(value, 1e-6))
    return 5.0                        # ineligible


def tpe_search(run: Run, seed: int) -> None:
    """Optuna TPE over specifications of bounded size.

    Encoding: an integer k (number of optional terms, 1..max_terms-1) and k categorical slots, each
    naming one optional term.  A slot that repeats an earlier term or is incompatible with the terms
    already chosen is skipped, so every sample decodes to a compatible specification within the size
    limit.  (A one-indicator-per-term encoding produces mostly over-sized specifications when the
    library has more than about twenty terms.)
    """
    import optuna

    optuna.logging.set_verbosity(optuna.logging.WARNING)
    sp = run.space
    n_slots = min(sp.max_terms - 1, len(sp.optional))

    def build(trial: "optuna.Trial") -> list[str]:
        k = trial.suggest_int("k", 1, n_slots)
        spec = ["edges"]
        for i in range(n_slots):
            term = trial.suggest_categorical(f"slot{i}", sp.optional)
            if i < k and term not in spec and sp.incompatibility([*spec, term]) is None:
                spec.append(term)
        return spec

    study = optuna.create_study(direction="minimize", sampler=optuna.samplers.TPESampler(
        seed=seed, n_startup_trials=5, multivariate=True))
    wasted = 0
    while run.remaining() > 0 and wasted < 50 * run.budget:
        trial = study.ask()
        ordered, error = sp.normalize(build(trial))
        if error:                                   # cannot happen by construction; kept as a guard
            study.tell(trial, 5.0)
            wasted += 1
            continue
        if run.tried(ordered):
            study.tell(trial, tpe_value(run.seen[sp.key(ordered)]))   # known value, no fit charged
            wasted += 1
            continue
        study.tell(trial, tpe_value(run.eval(ordered, "tpe")))
    if run.n_fits < run.budget:
        run.notes.append(f"tpe stopped after {run.n_fits} fits: {wasted} repeated proposals")


# =====================================================================
# LLM proposal mechanisms
# =====================================================================
STAGE1_SYSTEM = (
    "You are FORGE Stage I. Infer plausible network-formation mechanisms from the "
    "supplied domain context and observed network evidence, map them to admissible "
    "ERGM terms, and construct parsimonious candidate specifications. Return valid "
    "JSON only."
)
STAGE1_SCHEMA = {
    "network_summary": "one-sentence understanding of the network",
    "hypotheses": [{"mechanism": "...", "evidence_keys": ["..."], "evidence": "...", "term": "...",
                    "confidence": "high|medium|low"}],
    "specifications": [{"rank": 1, "terms": ["edges", "..."], "rationale": "..."}],
}


def stage1_instructions(n_low: int, n_high: int) -> str:
    count = f"{n_low}--{n_high}" if n_low != n_high else f"exactly {n_high} distinct"
    return f"""First identify plausible formation mechanisms.

For every proposed mechanism:
1. state the mechanism;
2. cite the exact observed evidence that motivates it;
3. provide the context-field keys used as evidence;
4. translate the mechanism into one exact admissible ERGM term.

Then construct {count} candidate ERGM specifications.

Rules:
- every specification must include edges;
- only use exact terms from the admissible universe;
- do not invent attributes;
- do not infer a mechanism solely because a corresponding ERGM term is available;
- prefer mechanisms supported by domain context or observed network evidence;
- avoid redundant terms;
- use at most eight terms in a specification;
- order specifications from most to least preferred.

Evidence-key rules:
- use dot-separated paths rooted at domain_description, basic, structural, or attributes;
- every evidence_keys entry must resolve to a real field in the supplied context;
- cite observed values faithfully; do not fabricate or alter numerical evidence.

Return exactly one JSON object with this schema (the ellipses describe values and
are not literal output):
"""


def stage1_messages(context: dict, n_low: int = 1, n_high: int = 3) -> list[dict]:
    observed = {"basic": context["basic"], "structural": context["structural"]}
    user = "\n".join([
        "Dataset:", context["dataset"], "",
        "Domain description:", context["domain_description"], "",
        "Observed network evidence:", json.dumps(observed, ensure_ascii=False, sort_keys=True, indent=2), "",
        "Available node/edge attributes:", json.dumps(context["attributes"], ensure_ascii=False, sort_keys=True, indent=2), "",
        "Admissible exact ERGM terms:", json.dumps(context["admissible_terms"], ensure_ascii=False, indent=2), "",
        stage1_instructions(n_low, n_high),
        json.dumps(STAGE1_SCHEMA, ensure_ascii=False, indent=2),
    ])
    return [{"role": "system", "content": STAGE1_SYSTEM}, {"role": "user", "content": user}]


def llm_candidates(run: Run, n_low: int, n_high: int, decode: Callable[[str], str] = lambda t: t) -> list[list[str]]:
    rec = run.chat(stage1_messages(run.context, n_low, n_high), "stage1")
    specs: list[list[str]] = []
    keys: set[str] = set()
    parsed = rec.get("parsed") or {}
    raw = parsed.get("specifications") if isinstance(parsed.get("specifications"), list) else []
    raw = sorted([s for s in raw if isinstance(s, dict)], key=lambda s: s.get("rank") if isinstance(s.get("rank"), int) else 99)
    invalid = 0
    for spec in raw[:n_high]:
        terms = spec.get("terms")
        if not isinstance(terms, list) or not all(isinstance(t, str) for t in terms):
            invalid += 1
            continue
        ordered, error = run.space.normalize([decode(t) for t in terms])
        if error or run.space.key(ordered) in keys:
            invalid += 1
            continue
        keys.add(run.space.key(ordered))
        specs.append(ordered)
    if invalid or rec.get("error"):
        run.notes.append(f"stage1: {invalid} invalid/duplicate proposals; error={rec.get('error')}")
    return specs


def stage3_prompt(run: Run, incumbent: dict, history: list[dict], encode: Callable[[str], str] = lambda t: t) -> str:
    result, _ = fe.load_cell(run.network, incumbent["terms"])
    comps = result["gof"][0]["components"]
    residuals = "\n".join(
        f"{r['component']}/{r['statistic']}: observed={r['observed']}, simulated_mean={r['simulated_mean']:.4g}, z={r['z']:.4f}"
        for r in fe.residual_table(comps, 12))
    if history:
        hist = "\n".join(
            f"Attempt {h['n']}: edit={h['edit'].get('edit_type')} remove={h['edit'].get('term_removed')} "
            f"add={h['edit'].get('term_added')}; status={h['status']}; accepted={h['accepted']}; "
            f"candidate_max_abs_z={h.get('q')}; density_error={h.get('density')}; reason={h['reason']}"
            for h in history)
    else:
        hist = "No previous Stage-III attempts."
    ctx = run.context
    pbic = incumbent.get("pbic")
    return "\n\n".join([
        "You are the Stage-III ERGM specification-refinement component of FORGE.",
        "Propose exactly one local edit. Statistical tools, not you, decide whether the result is stable or acceptable.",
        f"Dataset: {ctx['dataset']}",
        f"Domain description Q: {ctx['domain_description']}",
        f"Current exact terms: {' + '.join(encode(t) for t in incumbent['terms'])}",
        f"Current MPLE screening BIC (PBIC; not full-likelihood BIC): {pbic:.4f}" if pbic is not None else "Current PBIC: unavailable",
        f"Current GOF max |z|: {incumbent['q']:.6f}",
        "Declared single acceptance metric: GOF max |z|. An edit is kept only if the edited model can be estimated, "
        "the estimation converges, the simulated density is within 25% of the observed density, and max |z| strictly decreases.",
        "Largest current GOF residuals:\n" + residuals,
        "All previous statistical-tool feedback:\n" + hist,
        "Use failures diagnostically. Estimation failure, non-convergence, timeout, density mismatch, or GOF worsening "
        "require a different stable local revision. Preserve a plausible mechanism when possible by choosing another "
        "admissible representation or decay. Do not repeat an exact edit that was already attempted.",
        "Admissible exact terms:\n" + "\n".join(encode(t) for t in ctx["admissible_terms"]),
        'Return JSON only: {"edit_type":"add|remove|replace","term_removed":null,"term_added":null,'
        '"rationale":"brief diagnostic-grounded reason"}',
        "Never remove edges. Never include two decay settings from the same geometrically weighted term family.",
    ])


def llm_edit_refinement(run: Run, encode: Callable[[str], str] = lambda t: t, decode: Callable[[str], str] = lambda t: t) -> None:
    """Stage III: the LLM proposes one edit per attempt from diagnostics and full history."""
    history: list[dict] = []
    stalled = 0
    while run.remaining() > 0:
        incumbent = run.best
        rec = run.chat([{"role": "system", "content": "Propose one guarded ERGM edit and return valid JSON only."},
                        {"role": "user", "content": stage3_prompt(run, incumbent, history, encode)}], "stage3")
        edit = rec.get("parsed")
        entry: dict[str, Any] = {"n": len(history) + 1, "edit": edit or {}, "accepted": False}
        spec = None
        if not isinstance(edit, dict):
            entry.update(status="API_OR_JSON_ERROR", reason=str(rec.get("error")))
        else:
            internal = {**edit, "term_removed": decode(edit["term_removed"]) if edit.get("term_removed") else None,
                        "term_added": decode(edit["term_added"]) if edit.get("term_added") else None}
            spec, error = run.space.apply_edit(internal, incumbent["terms"])
            if error:
                entry.update(status="INVALID_EDIT", reason=error)
                spec = None
            elif run.tried(spec):
                entry.update(status="DUPLICATE", reason="this exact specification was already evaluated")
                spec = None
        if spec is None:
            history.append(entry)
            stalled += 1
            if stalled >= 3:
                run.notes.append("stage3 stopped: three consecutive unusable proposals")
                return
            continue
        stalled = 0
        step = run.eval(spec, "llm_edit", {"edit": edit, "rationale": edit.get("rationale")})
        accepted = run.best is step
        if step["eligible"]:
            reason = "accepted: strictly lowered max|z|" if accepted else "rejected: did not strictly lower max|z|"
        else:
            reason = {"FIT_FAIL": "estimation failed", "NOT_CONVERGED": "estimation did not converge",
                      "DENSITY_REJECT": "simulated density differs from observed by more than 25%",
                      "TIMEOUT": "wall-clock limit reached", "SIM_FAIL": "simulation failed",
                      "GOF_FAIL": "GOF could not be computed"}.get(step["status"], step["status"])
        entry.update(status=step["status"], accepted=accepted, reason=reason,
                     q=None if step["q"] is None else round(step["q"], 4),
                     density=None if step.get("density_abs_rel_error") is None else round(step["density_abs_rel_error"], 4))
        history.append(entry)


# =====================================================================
# Method registry
# =====================================================================
def run_method(method: str, run: Run, seed: int) -> dict:
    rng = random.Random(seed)
    try:
        if method == "random":
            random_search(run, rng)
        elif method == "stepwise":
            stepwise_forward(run, rng)
        elif method == "tpe":
            tpe_search(run, seed)
        elif method == "rand_rand":          # random Stage I  x random Stage III
            evaluate_starts(run, random_starts(run, rng), "random_start")
            random_edit_refinement(run, rng)
        elif method == "hill_null":          # edges-only start x random Stage III
            evaluate_starts(run, [["edges"]], "start_edges")
            random_edit_refinement(run, rng)
        elif method == "forge":              # LLM Stage I     x LLM Stage III
            evaluate_starts(run, llm_candidates(run, 1, 3), "llm_candidate")
            llm_edit_refinement(run)
        elif method == "llm_rand":           # LLM Stage I     x random Stage III
            evaluate_starts(run, llm_candidates(run, 1, 3), "llm_candidate")
            random_edit_refinement(run, rng)
        elif method == "rand_llm":           # random Stage I  x LLM Stage III
            evaluate_starts(run, random_starts(run, rng), "random_start")
            llm_edit_refinement(run)
        elif method == "llm_bestof":         # LLM proposals only, no statistical feedback
            for i, spec in enumerate(llm_candidates(run, run.budget, run.budget), 1):
                run.eval(spec, f"llm_candidate{i}")
        elif method in ("forge2", "llm2_rand", "rand_llm2", "s1v1_s3v2"):
            return run_method_v2(method, run, seed)
        elif method in ("forge3", "rand_llm3"):
            return run_method_v3(method, run, seed)
        elif method in ("forge4", "forge4b", "llm4_rand"):
            return run_method_v4(method, run, seed)
        else:
            raise ValueError(method)
    except BudgetExhausted:
        pass
    return run.finish()


# =====================================================================
# Forge v2 prompts (developed on the development networks only; see PROTOCOL.md)
# =====================================================================
STAGE1_V2_EXTRA = """
Additional requirements for the candidate specifications:
- return exactly three specifications that differ from one another in at least two terms;
- specification 1 is a conservative core model: at most four terms, only the best-supported mechanisms;
- specification 2 is your preferred model;
- specification 3 is a richer or alternative account that swaps or adds mechanisms;
- estimation must succeed: use one term per structural mechanism, and avoid stacking several
  endogenous dependence terms (for example closure, multiple-two-path, degree and star terms together)
  unless the evidence for each is strong, because such models often degenerate or fail to converge.
"""


def stage1_messages_v2(context: dict) -> list[dict]:
    msgs = stage1_messages(context, 3, 3)
    marker = "Return exactly one JSON object with this schema"
    user = msgs[1]["content"].replace(marker, STAGE1_V2_EXTRA.strip() + "\n\n" + marker, 1)
    return [msgs[0], {"role": "user", "content": user}]


def llm_candidates_v2(run: Run) -> list[list[str]]:
    rec = run.chat(stage1_messages_v2(run.context), "stage1v2")
    parsed = rec.get("parsed") or {}
    run.stage1_hypotheses = [h for h in (parsed.get("hypotheses") or []) if isinstance(h, dict)]
    specs, keys = [], set()
    raw = parsed.get("specifications") if isinstance(parsed.get("specifications"), list) else []
    raw = sorted([s for s in raw if isinstance(s, dict)], key=lambda s: s.get("rank") if isinstance(s.get("rank"), int) else 99)
    for spec in raw[:3]:
        terms = spec.get("terms")
        if not isinstance(terms, list) or not all(isinstance(t, str) for t in terms):
            continue
        ordered, error = run.space.normalize(terms)
        if error or run.space.key(ordered) in keys:
            run.notes.append(f"stage1 proposal dropped: {error or 'duplicate'}")
            continue
        keys.add(run.space.key(ordered))
        specs.append(ordered)
    return specs


def _coef_table(run: Run, incumbent: dict) -> str:
    result, _ = fe.load_cell(run.network, incumbent["terms"])
    fit = (result or {}).get("fit") or {}
    coefs, ses = fit.get("coefficients") or {}, fit.get("standard_errors") or {}
    lines = []
    for name, value in coefs.items():
        se = ses.get(name)
        ratio = f"{value / se:+.2f}" if isinstance(se, (int, float)) and se and se > 0 else "n/a"
        lines.append(f"{name}: estimate={value:+.4f}, se={se if se is None else round(se, 4)}, estimate/se={ratio}")
    return "\n".join(lines) if lines else "unavailable"


def _residuals_by_component(run: Run, incumbent: dict, per_component: int = 4) -> str:
    result, _ = fe.load_cell(run.network, incumbent["terms"])
    comps = result["gof"][0]["components"]
    out = []
    for comp, block in comps.items():
        rows = fe.residual_table({comp: block}, per_component)
        worst = abs(rows[0]["z"]) if rows else 0.0
        out.append(f"[{comp}] largest |z| = {worst:.2f}")
        out += [f"  {r['statistic']}: observed={r['observed']}, simulated_mean={r['simulated_mean']:.3g}, z={r['z']:+.2f}" for r in rows]
    return "\n".join(out)


def stage3_prompt_v2(run: Run, incumbent: dict, feedback: list[str]) -> str:
    ctx = run.context
    ledger = []
    for s in run.steps:
        tag = "ELIGIBLE" if s["eligible"] else s["status"]
        qtxt = f"max|z|={s['q']:.3f}" if s["q"] is not None and s["eligible"] else "max|z|=n/a"
        mark = "   <-- CURRENT MODEL" if s["spec_hash"] == incumbent["spec_hash"] else ""
        ledger.append(f"#{s['fit']} [{tag}] {qtxt}: {' + '.join(s['terms'])}{mark}")
    hyps = getattr(run, "stage1_hypotheses", None) or []
    hyp_text = "\n".join(f"- {h.get('mechanism')}: {h.get('term')}" for h in hyps) if hyps else "none recorded"
    observed = {"basic": ctx["basic"], "structural": ctx["structural"]}
    n_terms = len(incumbent["terms"])
    return "\n\n".join([
        "You are the Stage-III ERGM specification-refinement component of FORGE.",
        "Statistical tools fit and evaluate every model; you only propose what to try next. A proposal replaces the "
        "current model only if it can be estimated, the estimation converges, the simulated density is within 25% of "
        "the observed density, and the worst standardized goodness-of-fit residual (max |z|) strictly decreases.",
        f"Dataset: {ctx['dataset']}",
        f"Domain description: {ctx['domain_description']}",
        "Observed network evidence:\n" + json.dumps(observed, ensure_ascii=False, sort_keys=True),
        "Available node/edge attributes:\n" + json.dumps(ctx["attributes"], ensure_ascii=False, sort_keys=True),
        "Formation mechanisms hypothesised in Stage I:\n" + hyp_text,
        f"CURRENT MODEL ({n_terms} terms, limit {run.space.max_terms}): {' + '.join(incumbent['terms'])}",
        f"Current max |z|: {incumbent['q']:.4f}",
        "Fitted coefficients of the current model:\n" + _coef_table(run, incumbent),
        "Goodness-of-fit residuals of the current model, by statistic family "
        "(positive z: the observed network has more of this than the model simulates):\n"
        + _residuals_by_component(run, incumbent),
        "Every model evaluated so far in this search (never propose any of these again):\n" + "\n".join(ledger),
        ("Feedback on your previous response:\n" + "\n".join(feedback)) if feedback else "",
        "How to choose edits:\n"
        "1. Identify which statistic family drives max |z| and which formation mechanism could account for that "
        "specific misfit (for example a heavy degree tail, missing or excess shared partners, distances that are too short or long).\n"
        "2. Learn from the evaluated models above: note which terms lowered or raised max |z|, and which made estimation fail.\n"
        "3. If the current model is at or near the term limit, or contains a term with a small |estimate/se|, prefer "
        "replace or remove over add.\n"
        "4. Prefer mechanisms that are substantively plausible for this domain; do not add a term only because it is available.\n"
        "5. Each proposed edit must lead to a model that is not in the list of evaluated models.",
        "Admissible exact terms:\n" + "\n".join(ctx["admissible_terms"]),
        "Propose three different single edits of the CURRENT MODEL, ordered from most to least promising. Each edit adds one "
        "term, removes one term, or replaces one term. Never remove edges. Never include two decay settings from the same "
        "geometrically weighted family.",
        'Return JSON only: {"diagnosis":"one or two sentences on what the current model fails to reproduce",'
        '"edits":[{"edit_type":"add|remove|replace","term_removed":null,"term_added":null,"rationale":"brief reason"}]}',
    ])


def llm_edit_refinement_v2(run: Run) -> None:
    """Stage III v2: ranked shortlist of edits, full evaluation ledger, coefficients and per-family residuals."""
    feedback: list[str] = []
    stalled = 0
    while run.remaining() > 0:
        incumbent = run.best
        rec = run.chat([{"role": "system", "content": "Propose guarded ERGM edits and return valid JSON only."},
                        {"role": "user", "content": stage3_prompt_v2(run, incumbent, feedback)}], "stage3v2")
        parsed = rec.get("parsed") or {}
        edits = parsed.get("edits") if isinstance(parsed.get("edits"), list) else []
        feedback = []
        chosen = None
        for rank, edit in enumerate(edits[:3], 1):
            if not isinstance(edit, dict):
                continue
            spec, error = run.space.apply_edit(edit, incumbent["terms"])
            if error:
                feedback.append(f"edit {rank} was unusable: {error}")
            elif run.tried(spec):
                feedback.append(f"edit {rank} was unusable: it reproduces an already evaluated model")
            else:
                chosen = (rank, edit, spec)
                break
        if chosen is None:
            if not feedback:
                feedback.append(f"no usable edit was returned ({rec.get('error') or 'empty edits list'})")
            stalled += 1
            if stalled >= 3:
                run.notes.append("stage3 stopped: three consecutive responses without a usable edit")
                return
            continue
        stalled = 0
        rank, edit, spec = chosen
        run.eval(spec, "llm_edit", {"edit": edit, "rationale": edit.get("rationale"), "shortlist_rank": rank})


def run_method_v2(method: str, run: Run, seed: int) -> dict:
    rng = random.Random(seed)
    try:
        if method == "forge2":            # v2 Stage I x v2 Stage III
            evaluate_starts(run, llm_candidates_v2(run), "llm_candidate")
            llm_edit_refinement_v2(run)
        elif method == "llm2_rand":       # v2 Stage I x random Stage III
            evaluate_starts(run, llm_candidates_v2(run), "llm_candidate")
            random_edit_refinement(run, rng)
        elif method == "rand_llm2":       # random Stage I x v2 Stage III
            evaluate_starts(run, random_starts(run, rng), "random_start")
            llm_edit_refinement_v2(run)
        elif method == "s1v1_s3v2":       # v1 Stage I x v2 Stage III (isolates the Stage III change)
            evaluate_starts(run, llm_candidates(run, 1, 3), "llm_candidate")
            llm_edit_refinement_v2(run)
        else:
            raise ValueError(method)
    except BudgetExhausted:
        pass
    return run.finish()


# =====================================================================
# Forge Stage III v3: adequacy first, then support (BIC)
# =====================================================================
def _status_line(step: dict) -> str:
    if not step["eligible"]:
        return f"[{step['status']}]"
    p = step.get("gof_p")
    bic = step.get("bic")
    return (f"[{'ADEQUATE' if step.get('adequate') else 'not adequate'}; GOF p={p if p is None else round(p, 2)}; "
            f"max|z|={step['q']:.2f}; BIC={'n/a' if bic is None else round(bic, 1)}]")


def stage3_prompt_v3(run: Run, incumbent: dict, feedback: list[str]) -> str:
    ctx = run.context
    ledger = [f"#{s['fit']} {_status_line(s)} {' + '.join(s['terms'])}"
              + ("   <-- CURRENT MODEL" if s["spec_hash"] == incumbent["spec_hash"] else "") for s in run.steps]
    hyps = getattr(run, "stage1_hypotheses", None) or []
    hyp_text = "\n".join(f"- {h.get('mechanism')}: {h.get('term')}" for h in hyps) if hyps else "none recorded"
    observed = {"basic": ctx["basic"], "structural": ctx["structural"]}
    adequate = bool(incumbent.get("adequate"))
    if adequate:
        focus = ("The current model IS adequate, so the task is now support and parsimony (lower BIC):\n"
                 "- add a substantively plausible mechanism that the domain description or the attribute and dyadic-covariate "
                 "evidence points to and that the model does not yet represent; such effects can carry large likelihood gains "
                 "that the structural goodness-of-fit statistics cannot see; or\n"
                 "- remove or replace a term whose |estimate/se| is small, since BIC charges for every term that is not pulling its weight.")
    else:
        focus = ("The current model is NOT adequate, so the task is to explain the structural misfit:\n"
                 "- find the statistic family with the largest residuals and ask which formation mechanism would generate the "
                 "structure the model fails to reproduce (for example popularity or activity differences for degree tails, "
                 "closure or brokerage for shared partners, reach for distances);\n"
                 "- add a term for that mechanism, or replace a term that represents the wrong version of it;\n"
                 "- attribute and covariate terms rarely repair a structural misfit on their own.")
    return "\n\n".join(x for x in [
        "You are the Stage-III refinement component of FORGE. The aim is a network formation theory for this system, written "
        "as an ERGM: a set of mechanisms that reproduces the observed network and is the best-supported such account, with no "
        "unsupported mechanisms.",
        "How models are judged (by statistical tools, never by you):\n"
        "1. A model must be estimable, its estimation must converge, and its simulated density must be within 25% of the observed "
        "density; otherwise it is discarded.\n"
        "2. Adequacy: a simulation-based goodness-of-fit test on the degree, shared-partner and geodesic-distance distributions. "
        "The model is adequate when the test does not reject it (GOF p >= 0.05).\n"
        "3. An adequate model always beats an inadequate one. Of two inadequate models, the one with the smaller worst "
        "standardized residual (max |z|) wins. Of two adequate models, the one with the lower BIC wins.\n"
        "The current model is replaced only by a model that wins under these rules.",
        f"Dataset: {ctx['dataset']}",
        f"Domain description: {ctx['domain_description']}",
        "Observed network evidence:\n" + json.dumps(observed, ensure_ascii=False, sort_keys=True),
        "Available attributes and dyadic covariates:\n" + json.dumps(ctx["attributes"], ensure_ascii=False, sort_keys=True),
        "Formation mechanisms hypothesised in Stage I:\n" + hyp_text,
        f"CURRENT MODEL ({len(incumbent['terms'])} terms, limit {run.space.max_terms}): {' + '.join(incumbent['terms'])}\n"
        f"Status: {_status_line(incumbent)}",
        "Fitted coefficients of the current model:\n" + _coef_table(run, incumbent),
        "Goodness-of-fit residuals of the current model, by statistic family "
        "(positive z: the observed network has more of this than the model simulates):\n" + _residuals_by_component(run, incumbent),
        "Every model evaluated so far in this search (never propose any of these again):\n" + "\n".join(ledger),
        ("Feedback on your previous response:\n" + "\n".join(feedback)) if feedback else "",
        focus,
        "Also: learn from the evaluated models above (which terms helped, which made estimation fail); when the model is at the "
        "term limit use replace or remove; prefer mechanisms that are substantively plausible for this domain and do not add a "
        "term only because it is available.",
        "Admissible exact terms:\n" + "\n".join(ctx["admissible_terms"]),
        "Propose three different single edits of the CURRENT MODEL, ordered from most to least promising. Each edit adds one "
        "term, removes one term, or replaces one term. Never remove edges. Never include two decay settings from the same "
        "geometrically weighted family, or two nodematch variants of the same attribute.",
        'Return JSON only: {"diagnosis":"one or two sentences on what the current theory fails to explain or which part of it is unsupported",'
        '"edits":[{"edit_type":"add|remove|replace","term_removed":null,"term_added":null,"rationale":"brief reason"}]}',
    ] if x)


def llm_candidates_logged(run: Run) -> list[list[str]]:
    """v1 Stage I prompt (mechanism-first, 1-3 ranked candidates); also keeps the stated hypotheses for Stage III."""
    specs = llm_candidates(run, 1, 3)
    try:
        rec = json.loads((run.out_dir / "llm_calls" / "001_stage1.json").read_text())
        run.stage1_hypotheses = [h for h in ((rec.get("parsed") or {}).get("hypotheses") or []) if isinstance(h, dict)]
    except Exception:
        run.stage1_hypotheses = []
    return specs


def llm_edit_refinement_v3(run: Run) -> None:
    feedback: list[str] = []
    stalled = 0
    while run.remaining() > 0:
        incumbent = run.best
        rec = run.chat([{"role": "system", "content": "Propose guarded ERGM edits and return valid JSON only."},
                        {"role": "user", "content": stage3_prompt_v3(run, incumbent, feedback)}], "stage3v3")
        parsed = rec.get("parsed") or {}
        edits = parsed.get("edits") if isinstance(parsed.get("edits"), list) else []
        feedback = []
        chosen = None
        for rank, edit in enumerate(edits[:3], 1):
            if not isinstance(edit, dict):
                continue
            spec, error = run.space.apply_edit(edit, incumbent["terms"])
            if error:
                feedback.append(f"edit {rank} was unusable: {error}")
            elif run.tried(spec):
                feedback.append(f"edit {rank} was unusable: it reproduces an already evaluated model")
            else:
                chosen = (rank, edit, spec)
                break
        if chosen is None:
            if not feedback:
                feedback.append(f"no usable edit was returned ({rec.get('error') or 'empty edits list'})")
            stalled += 1
            if stalled >= 3:
                run.notes.append("stage3 stopped: three consecutive responses without a usable edit")
                return
            continue
        stalled = 0
        rank, edit, spec = chosen
        run.eval(spec, "llm_edit", {"edit": edit, "rationale": edit.get("rationale"), "shortlist_rank": rank,
                                    "diagnosis": parsed.get("diagnosis")})


def run_method_v3(method: str, run: Run, seed: int) -> dict:
    rng = random.Random(seed)
    try:
        if method == "forge3":              # LLM Stage I x LLM Stage III (v3)
            evaluate_starts(run, llm_candidates_logged(run), "llm_candidate")
            llm_edit_refinement_v3(run)
        elif method == "rand_llm3":         # random Stage I x LLM Stage III (v3)
            evaluate_starts(run, random_starts(run, rng), "random_start")
            llm_edit_refinement_v3(run)
        else:
            raise ValueError(method)
    except BudgetExhausted:
        pass
    return run.finish()


# =====================================================================
# Stage I v4: evidence is shown next to what density alone would produce
# =====================================================================
def null_reference(context: dict) -> dict:
    """Values expected in a random graph with the same number of nodes and the same density.

    Lets the model judge whether an observed statistic is evidence for a mechanism or only
    a by-product of density (for example reciprocity in a dense network).
    """
    b, st = context["basic"], context["structural"]
    n, p, directed = int(b["nodes"]), float(b["density"]), bool(b["directed"])
    ref: dict[str, Any] = {}
    p_und = 1 - (1 - p) ** 2 if directed else p            # density after ignoring direction
    clo = st.get("closure") or {}
    if clo.get("global_transitivity_undirected_collapse") is not None:
        obs = float(clo["global_transitivity_undirected_collapse"])
        ref["transitivity"] = {"observed": round(obs, 4), "expected_from_density_alone": round(p_und, 4),
                               "observed_to_expected": round(obs / p_und, 2) if p_und > 0 else None}
    sd_one = math.sqrt((n - 1) * p * (1 - p))               # binomial sd of in-, out- or undirected degree
    if directed and st.get("directed"):
        d = st["directed"]
        if d.get("reciprocity_edge_fraction") is not None:
            obs = float(d["reciprocity_edge_fraction"])
            ref["reciprocity"] = {"observed": round(obs, 4), "expected_from_density_alone": round(p, 4),
                                  "observed_to_expected": round(obs / p, 2) if p > 0 else None}
        for key, label in (("indegree", "indegree_sd"), ("outdegree", "outdegree_sd")):
            if (d.get(key) or {}).get("sd") is not None and sd_one > 0:
                obs = float(d[key]["sd"])
                ref[label] = {"observed": round(obs, 3), "expected_from_density_alone": round(sd_one, 3),
                              "observed_to_expected": round(obs / sd_one, 2)}
    elif (st.get("degree") or {}).get("sd") is not None and sd_one > 0:
        obs = float(st["degree"]["sd"])
        ref["degree_sd"] = {"observed": round(obs, 3), "expected_from_density_alone": round(sd_one, 3),
                            "observed_to_expected": round(obs / sd_one, 2)}
    exp_iso = n * (1 - p) ** ((2 if directed else 1) * (n - 1))
    ref["isolates"] = {"observed": b.get("isolates"), "expected_from_density_alone": round(exp_iso, 2)}
    dyadic = (context.get("attributes") or {}).get("dyadic") or {}
    for name, info in dyadic.items():
        ref[f"ties_coinciding_with_{name}"] = {
            "observed_share_of_ties": round(float(info["share_of_network_ties_with_covariate_tie"]), 4),
            "expected_if_unrelated": round(float(info["covariate_density"]), 4)}
    return ref


STAGE1_V4_EXTRA = """How to weigh the evidence:
- "Reference values" below give what a random graph with the same density would show. Treat a structural
  statistic as evidence for a mechanism only when it clearly departs from its reference value
  (observed_to_expected well above or below 1); a statistic close to its reference value is explained by density alone.
- For categorical attributes use observed_to_chance_ratio in the same way; for dyadic covariates compare the
  observed share of ties with the share expected if the covariate were unrelated.
- Degree spread well above its reference value points to popularity or activity differences between actors,
  which need a degree-related or actor-attribute mechanism.

How the candidates will be judged (by statistical tools, not by you):
- a specification must first reproduce the degree, shared-partner and geodesic-distance distributions of the network
  (a goodness-of-fit test), so the structural mechanisms that the evidence supports have to be represented;
- among specifications that pass, the one with the lowest BIC is preferred, so every term must earn its place:
  a mechanism without support in the evidence costs more than it gains.
"""


def stage1_messages_v4(context: dict) -> list[dict]:
    msgs = stage1_messages(context, 1, 3)
    user = msgs[1]["content"]
    ref_block = ("Reference values (random graph with the same density):\n"
                 + json.dumps(null_reference(context), ensure_ascii=False, indent=2) + "\n")
    user = user.replace("Available node/edge attributes:", ref_block + "\nAvailable node/edge attributes:", 1)
    marker = "Return exactly one JSON object with this schema"
    user = user.replace(marker, STAGE1_V4_EXTRA + "\n" + marker, 1)
    return [msgs[0], {"role": "user", "content": user}]


def llm_candidates_v4(run: Run, builder=None, tag: str = "stage1v4") -> list[list[str]]:
    rec = run.chat((builder or stage1_messages_v4)(run.context), tag)
    parsed = rec.get("parsed") or {}
    run.stage1_hypotheses = [h for h in (parsed.get("hypotheses") or []) if isinstance(h, dict)]
    specs, keys = [], set()
    raw = parsed.get("specifications") if isinstance(parsed.get("specifications"), list) else []
    raw = sorted([s for s in raw if isinstance(s, dict)], key=lambda s: s.get("rank") if isinstance(s.get("rank"), int) else 99)
    for spec in raw[:3]:
        terms = spec.get("terms")
        if not isinstance(terms, list) or not all(isinstance(t, str) for t in terms):
            continue
        ordered, error = run.space.normalize(terms)
        if error or run.space.key(ordered) in keys:
            run.notes.append(f"stage1 proposal dropped: {error or 'duplicate'}")
            continue
        keys.add(run.space.key(ordered))
        specs.append(ordered)
    if rec.get("error"):
        run.notes.append(f"stage1 error: {rec.get('error')}")
    return specs


def run_method_v4(method: str, run: Run, seed: int) -> dict:
    rng = random.Random(seed)
    try:
        if method == "forge4":               # Stage I v4 x Stage III v3
            evaluate_starts(run, llm_candidates_v4(run), "llm_candidate")
            llm_edit_refinement_v3(run)
        elif method == "forge4b":            # Stage I v4b x Stage III v3
            evaluate_starts(run, llm_candidates_v4b(run), "llm_candidate")
            llm_edit_refinement_v3(run)
        elif method == "llm4_rand":          # Stage I v4 x random Stage III
            evaluate_starts(run, llm_candidates_v4(run), "llm_candidate")
            random_edit_refinement(run, rng)
        else:
            raise ValueError(method)
    except BudgetExhausted:
        pass
    return run.finish()


# Stage I v4b: v1 prompt + reference values as plain evidence + how candidates are judged (no weighing rules)
STAGE1_V4B_EXTRA = """About the reference values: they show what a random graph with the same number of nodes and the same
density would produce, so that the strength of each observed signal can be gauged. Departures in either direction are
informative (a degree spread below its reference means degrees are more even than chance; above it, more unequal).

How the candidates will be judged (by statistical tools, not by you): a specification must first reproduce the degree,
shared-partner and geodesic-distance distributions of the network (a goodness-of-fit test); among specifications that pass,
the one with the lowest BIC is preferred, so a term without support in the evidence costs more than it gains.
"""


def stage1_messages_v4b(context: dict) -> list[dict]:
    msgs = stage1_messages(context, 1, 3)
    user = msgs[1]["content"]
    ref_block = ("Reference values (random graph with the same density):\n"
                 + json.dumps(null_reference(context), ensure_ascii=False, indent=2) + "\n")
    user = user.replace("Available node/edge attributes:", ref_block + "\nAvailable node/edge attributes:", 1)
    marker = "Return exactly one JSON object with this schema"
    user = user.replace(marker, STAGE1_V4B_EXTRA + "\n" + marker, 1)
    return [msgs[0], {"role": "user", "content": user}]


def llm_candidates_v4b(run: Run) -> list[list[str]]:
    return llm_candidates_v4(run, stage1_messages_v4b, "stage1v4b")
