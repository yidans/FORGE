"""OpenRouter client with full call logging (settings, tokens, cost, latency)."""

from __future__ import annotations

import hashlib
import json
import os
import re
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

EXP = Path(__file__).resolve().parents[1]
ENDPOINT = "https://openrouter.ai/api/v1/chat/completions"
SETTINGS = {
    "model": os.environ.get("FORGE_LLM_MODEL", "openai/gpt-5.4"),
    "temperature": 0,
    "top_p": 1,
    "max_tokens": 8192,
    "request_timeout_seconds": 240,
    "transport_attempts": 6,
}


class BudgetCapReached(RuntimeError):
    """The spending cap set for this batch (FORGE_LLM_BUDGET_USD) has been reached."""


def _ledger_total(add: float | None = None) -> float | None:
    """Shared spend ledger for one batch. Returns the running total, optionally after adding a cost."""
    path = os.environ.get("FORGE_LLM_LEDGER")
    if not path:
        return None
    import fcntl
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a+") as fh:
        fcntl.flock(fh, fcntl.LOCK_EX)
        fh.seek(0)
        total = sum(float(x) for x in fh.read().split() if x)
        if add:
            fh.write(f"{add:.6f}\n")
            total += add
        fcntl.flock(fh, fcntl.LOCK_UN)
    return total


class TransportFailure(RuntimeError):
    """No completion was returned after all transport attempts."""


class CreditsExhausted(RuntimeError):
    """The provider refused the request for lack of credits (HTTP 402)."""


def _api_key() -> str:
    key = os.environ.get("OPENROUTER_API_KEY", "")
    if not key:
        env = EXP.parents[1] / ".env"
        if env.exists():
            for raw in env.read_text().splitlines():
                if raw.strip().startswith("OPENROUTER_API_KEY="):
                    key = raw.split("=", 1)[1].strip().strip("\"'")
    if not key:
        raise RuntimeError("OPENROUTER_API_KEY is unavailable")
    return key


def chat_json(messages: list[dict], log_path: Path, seed: int | None = None, model: str | None = None) -> dict:
    """One JSON-mode completion. Returns {"parsed", "error", "usage", ...} and logs everything.

    Transport failures (HTTP 429/5xx, timeouts) are retried; a returned completion is
    never re-rolled for content.
    """
    if log_path.exists():
        prior = json.loads(log_path.read_text())
        # replay only calls that actually returned a completion; failed transport is retried
        if prior.get("messages") == messages and prior.get("content") is not None:
            return prior
    cap = os.environ.get("FORGE_LLM_BUDGET_USD")
    cap_file = Path(os.environ.get("FORGE_LLM_LEDGER", "") + ".cap")
    if cap is not None and cap_file.is_file():
        # the cap of a running batch can be raised by writing a number to <ledger>.cap
        try:
            cap = str(max(float(cap), float(cap_file.read_text().strip())))
        except ValueError:
            pass
    if cap is not None:
        spent = _ledger_total()
        if spent is None:
            raise RuntimeError("FORGE_LLM_BUDGET_USD is set but FORGE_LLM_LEDGER is not")
        if spent >= float(cap):
            raise BudgetCapReached(f"batch spend ${spent:.2f} reached the cap ${float(cap):.2f}")
    body: dict[str, Any] = {
        "model": model or SETTINGS["model"], "messages": messages,
        "temperature": SETTINGS["temperature"], "top_p": SETTINGS["top_p"],
        "max_tokens": SETTINGS["max_tokens"], "response_format": {"type": "json_object"},
        "usage": {"include": True},
    }
    if seed is not None:
        body["seed"] = int(seed)
    key = _api_key()
    attempts, envelope = [], None
    started = time.time()
    dropped: list[str] = []
    attempt = 0
    while attempt < SETTINGS["transport_attempts"]:
        attempt += 1
        t0 = time.time()
        req = urllib.request.Request(ENDPOINT, data=json.dumps(body).encode(), method="POST", headers={
            "Authorization": f"Bearer {key}", "Content-Type": "application/json", "Accept": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=SETTINGS["request_timeout_seconds"]) as resp:
                envelope = json.loads(resp.read())
            if isinstance(envelope, dict) and envelope.get("choices"):
                attempts.append({"attempt": attempt, "status": "OK", "seconds": time.time() - t0})
                break
            attempts.append({"attempt": attempt, "status": "NO_CHOICES", "body": json.dumps(envelope)[:500]})
            envelope = None
        except urllib.error.HTTPError as err:
            text = err.read().decode(errors="replace")[:500]
            attempts.append({"attempt": attempt, "status": "HTTP_ERROR", "code": err.code, "body": text})
            if err.code == 402:
                # out of credits: this is not a model outcome; abort the run so it can be rerun cleanly
                raise CreditsExhausted(text)
            if err.code in {400, 404, 422}:
                # the provider rejects a request parameter: drop optional ones in a fixed order and retry
                for name in ("response_format", "seed", "top_p", "temperature"):
                    if name in body:
                        body.pop(name)
                        dropped.append(name)
                        break
                else:
                    break
                continue
            if err.code not in {408, 429, 500, 502, 503, 504}:
                break
        except Exception as err:  # transport only
            attempts.append({"attempt": attempt, "status": "TRANSPORT_ERROR", "error": str(err)[:300]})
        time.sleep(min(30.0, 4.0 * attempt))
    parsed, error, content = None, None, None
    if envelope is None:
        error = "no successful response"
    else:
        try:
            content = envelope["choices"][0]["message"]["content"]
            cleaned = re.sub(r"^```(?:json)?\s*|\s*```$", "", (content or "").strip(), flags=re.I)
            try:
                parsed = json.loads(cleaned)
            except json.JSONDecodeError:   # text around the object: take the outermost braces
                parsed = json.loads(cleaned[cleaned.index("{"):cleaned.rindex("}") + 1])
            if not isinstance(parsed, dict):
                parsed, error = None, "assistant JSON is not an object"
        except Exception as exc:
            error = f"unparseable completion: {exc}"
    usage = (envelope or {}).get("usage") or {}
    _ledger_total(float(usage.get("cost") or 0.0))
    if envelope is None:
        # no completion after all transport attempts: never record this as a model answer
        raise TransportFailure(json.dumps(attempts)[:600])
    record = {
        "messages": messages, "settings": {k: body.get(k) for k in ("model", "temperature", "top_p", "max_tokens", "seed")},
        "parameters_dropped": dropped,
        "model_returned": (envelope or {}).get("model"), "provider": (envelope or {}).get("provider"),
        "response_id": (envelope or {}).get("id"), "content": content, "parsed": parsed, "error": error,
        "usage": {"prompt_tokens": usage.get("prompt_tokens"), "completion_tokens": usage.get("completion_tokens"),
                  "reasoning_tokens": (usage.get("completion_tokens_details") or {}).get("reasoning_tokens"),
                  "total_tokens": usage.get("total_tokens"), "cost_usd": usage.get("cost")},
        "attempts": attempts, "seconds": time.time() - started,
        "prompt_sha256": hashlib.sha256(json.dumps(messages, sort_keys=True).encode()).hexdigest(),
    }
    log_path.parent.mkdir(parents=True, exist_ok=True)
    tmp = log_path.with_suffix(".tmp")
    tmp.write_text(json.dumps(record, indent=1))
    os.replace(tmp, log_path)
    return record
