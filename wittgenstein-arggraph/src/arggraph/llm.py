"""Agent backends and the structured-output call wrapper.

Every agent role is one non-interactive Claude Code session (`claude -p`),
run in a throw-away sandbox directory that contains ONLY the files that role is
allowed to see. `--restricted` confines the file tools to that directory and
`--safe-mode` drops CLAUDE.md, skills, hooks, plugins and MCP servers, so the
scaffold is identical for every model and no evaluation data is reachable.

`MockBackend` gives deterministic offline behaviour for tests and dry runs.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
import threading
import time
import uuid
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable

PACKAGE_ROOT = Path(__file__).resolve().parents[2]
PROMPT_DIR = PACKAGE_ROOT / "prompts"

AGENT_TOOLS = "Read,Glob,Grep,Write"
LIMIT_RE = re.compile(
    r"hit your .*limit|usage limit|rate limit|limit reached|Failed to authenticate|overloaded|"
    r"API Error: (401|403|429|5\d\d)|Credit balance", re.I)


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def load_prompt(name: str) -> str:
    return (PROMPT_DIR / f"{name}.md").read_text(encoding="utf-8")


def prompt_hashes() -> dict[str, str]:
    return {p.stem: sha256_text(p.read_text(encoding="utf-8")) for p in sorted(PROMPT_DIR.glob("*.md"))}


def render(template: str, variables: dict[str, Any]) -> str:
    """Substitute `{{name}}` placeholders; unknown placeholders are an error."""
    def sub(m: re.Match) -> str:
        key = m.group(1)
        if key not in variables:
            raise KeyError(f"prompt variable {key!r} not provided")
        v = variables[key]
        return v if isinstance(v, str) else json.dumps(v, ensure_ascii=False, indent=1)
    return re.sub(r"\{\{([a-z_0-9]+)\}\}", sub, template)


def parse_json_response(text: str | None) -> Any:
    """Extract a JSON object from model text (fences and surrounding prose tolerated)."""
    if not text:
        raise ValueError("empty response")
    t = text.strip()
    fence = re.search(r"```(?:json)?\s*(\{.*\})\s*```", t, re.S)
    if fence:
        t = fence.group(1)
    try:
        return json.loads(t)
    except json.JSONDecodeError:
        pass
    start, end = t.find("{"), t.rfind("}")
    if start == -1 or end <= start:
        raise ValueError("no JSON object found in response")
    return json.loads(t[start:end + 1])


class AgentError(RuntimeError):
    pass


class UsageLimitAbort(AgentError):
    pass


@dataclass
class RawResult:
    text: str
    output_file: str | None
    meta: dict[str, Any]


@dataclass
class ClaudeCodeBackend:
    """Runs each role as `claude -p` inside an isolated sandbox directory."""
    sandbox_root: Path = field(default_factory=lambda: Path(
        os.environ.get("ARGGRAPH_SANDBOX_DIR", Path.home() / ".arggraph-sandbox")))
    concurrency: int = 4
    timeout_s: int = 2400
    limit_wait_s: int = 1800
    max_limit_waits: int = 16
    name: str = "claude_code"

    def __post_init__(self) -> None:
        self._sem = threading.Semaphore(self.concurrency)
        self._exe = shutil.which("claude")
        self.sandbox_root = Path(self.sandbox_root)

    def version(self) -> str:
        try:
            return subprocess.run([self._exe, "--version"], capture_output=True, text=True,
                                  timeout=60).stdout.strip()
        except Exception as exc:  # noqa: BLE001
            return f"unknown ({exc})"

    def run(self, role: str, prompt: str, model: str, files: dict[str, Any] | None = None,
            variables: dict[str, Any] | None = None) -> RawResult:
        if not self._exe:
            raise AgentError("claude CLI not found on PATH")
        box = self.sandbox_root / f"{role.lower()}-{uuid.uuid4().hex[:12]}"
        box.mkdir(parents=True, exist_ok=True)
        try:
            for rel, src in (files or {}).items():
                dst = box / rel
                dst.parent.mkdir(parents=True, exist_ok=True)
                if isinstance(src, Path):
                    if src.is_dir():
                        shutil.copytree(src, dst, dirs_exist_ok=True)
                    else:
                        shutil.copyfile(src, dst)
                else:
                    dst.write_text(src, encoding="utf-8")
            cmd = [self._exe, "-p", "--safe-mode", "--restricted", "--strict-mcp-config",
                   "--tools", AGENT_TOOLS, "--permission-mode", "acceptEdits",
                   "--model", model, "--output-format", "json", "--no-session-persistence"]
            waits = 0
            while True:
                started = time.time()
                with self._sem:
                    try:
                        proc = subprocess.run(cmd, input=prompt, capture_output=True, text=True,
                                              encoding="utf-8", errors="replace", cwd=str(box),
                                              timeout=self.timeout_s)
                        stdout, stderr, code = proc.stdout, proc.stderr, proc.returncode
                    except subprocess.TimeoutExpired:
                        stdout, stderr, code = "", f"timeout after {self.timeout_s}s", -9
                elapsed = time.time() - started
                payload: dict[str, Any] = {}
                try:
                    payload = json.loads(stdout.strip().splitlines()[-1]) if stdout.strip() else {}
                except (json.JSONDecodeError, IndexError):
                    payload = {}
                text = str(payload.get("result") or "")
                failed = code != 0 or payload.get("is_error") or not payload
                if failed and LIMIT_RE.search(f"{text}\n{stdout[-600:]}\n{stderr[-600:]}"):
                    waits += 1
                    if waits > self.max_limit_waits:
                        raise UsageLimitAbort(f"usage limit persists: {text or stderr[-300:]}")
                    print(f"    [limit] {role}/{model}: {(text or stderr)[:140]!r} — waiting "
                          f"{self.limit_wait_s // 60} min ({waits}/{self.max_limit_waits})",
                          flush=True)
                    time.sleep(self.limit_wait_s)
                    continue
                break
            out_file = box / "output.json"
            output = out_file.read_text(encoding="utf-8") if out_file.exists() else None
            usage = payload.get("usage") or {}
            meta = {
                "backend": self.name, "role": role, "model": model, "exit_code": code,
                "is_error": bool(failed), "duration_s": round(elapsed, 2),
                "cost_usd": payload.get("total_cost_usd"),
                "num_turns": payload.get("num_turns"),
                "input_tokens": (usage.get("input_tokens") or 0)
                + (usage.get("cache_creation_input_tokens") or 0)
                + (usage.get("cache_read_input_tokens") or 0),
                "output_tokens": usage.get("output_tokens"),
                "stop_reason": payload.get("stop_reason"),
                "permission_denials": len(payload.get("permission_denials") or []),
                "stderr_tail": stderr[-300:] if failed else "",
                "limit_waits": waits,
            }
            return RawResult(text=text, output_file=output, meta=meta)
        finally:
            shutil.rmtree(box, ignore_errors=True)


@dataclass
class MockBackend:
    """Deterministic offline backend: `responders[role](variables) -> dict`."""
    responders: dict[str, Callable[[dict[str, Any]], Any]] = field(default_factory=dict)
    name: str = "mock"
    calls: list[tuple[str, str]] = field(default_factory=list)

    def version(self) -> str:
        return "mock-backend"

    def run(self, role: str, prompt: str, model: str, files: dict[str, Any] | None = None,
            variables: dict[str, Any] | None = None) -> RawResult:
        from .mock import default_responders  # local import: avoids a cycle
        self.calls.append((role, model))
        fn = self.responders.get(role) or default_responders().get(role)
        if fn is None:
            raise AgentError(f"mock backend has no responder for role {role}")
        data = fn(variables or {})
        meta = {"backend": self.name, "role": role, "model": model, "exit_code": 0,
                "is_error": False, "duration_s": 0.0, "cost_usd": 0.0, "num_turns": 1,
                "input_tokens": len(prompt) // 4, "output_tokens": 0, "limit_waits": 0}
        return RawResult(text="DONE", output_file=json.dumps(data), meta=meta)


@dataclass
class AgentResult:
    data: Any
    trace: dict[str, Any]


def call_agent(backend: Any, role: str, template: str, variables: dict[str, Any], model: str,
               files: dict[str, Any] | None = None,
               validator: Callable[[Any], list[str]] | None = None,
               trace_dir: Path | None = None, trace_name: str | None = None,
               max_attempts: int = 3) -> AgentResult:
    """Run one agent role with retries and structured-output validation.

    `validator(data)` returns a list of problems; it may normalise `data` in
    place. A non-empty list triggers a retry that carries the problems back to
    the agent. The trace (prompt hash, per-attempt cost/latency, raw output) is
    written to `trace_dir`.
    """
    tpl = load_prompt(template)
    base_prompt = render(tpl, variables)
    trace: dict[str, Any] = {
        "role": role, "template": template, "template_sha256": sha256_text(tpl),
        "prompt_sha256": sha256_text(base_prompt), "prompt_chars": len(base_prompt),
        "model": model, "started_at": now_iso(), "attempts": [], "ok": False,
    }
    feedback = ""
    data: Any = None
    for attempt in range(1, max_attempts + 1):
        raw = backend.run(role, base_prompt + feedback, model, files=files, variables=variables)
        entry = dict(raw.meta, attempt=attempt)
        problems: list[str] = []
        try:
            try:
                data = parse_json_response(raw.output_file)
            except ValueError:
                data = parse_json_response(raw.text)
        except (ValueError, json.JSONDecodeError) as exc:
            problems = [f"output was not parseable JSON: {exc}"]
            data = None
            entry["raw_tail"] = (raw.text or "")[-400:]
        if data is not None and validator is not None:
            problems = validator(data)
        entry["problems"] = problems[:12]
        trace["attempts"].append(entry)
        if not problems:
            trace["ok"] = True
            break
        feedback = ("\n\n---\nYOUR PREVIOUS ATTEMPT WAS REJECTED by the validator. Fix these "
                    "problems and write the complete corrected JSON to output.json again:\n- "
                    + "\n- ".join(problems[:12]))
    trace["finished_at"] = now_iso()
    trace["duration_s"] = round(sum(a.get("duration_s") or 0 for a in trace["attempts"]), 2)
    trace["cost_usd"] = round(sum(a.get("cost_usd") or 0 for a in trace["attempts"]), 6)
    if trace_dir is not None:
        trace_dir.mkdir(parents=True, exist_ok=True)
        name = trace_name or role.lower()
        (trace_dir / f"{name}.json").write_text(
            json.dumps(dict(trace, output=data), ensure_ascii=False, indent=1), encoding="utf-8")
    if not trace["ok"]:
        raise AgentError(f"{role} failed after {max_attempts} attempts: "
                         f"{trace['attempts'][-1].get('problems')}")
    return AgentResult(data=data, trace=trace)


OUTPUT_INSTRUCTIONS = (
    "## Output\n\n"
    "Write your answer as ONE valid JSON object to the file `output.json` in the current "
    "directory using the Write tool (UTF-8, no comments, no trailing commas, no Markdown "
    "fences). Then reply with the single word DONE. Do not print the JSON in your reply."
)
