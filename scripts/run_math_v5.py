#!/usr/bin/env python3
"""Run orchestrate-math-v5 on one paper through headless Claude Code, with a
model profile per role, and account for the tokens each role used.

    python scripts/run_math_v5.py PAPER [--tag TAG] [--profile balanced]
        [--orchestrator-model ID] [--role-model prover=haiku ...]
        [--claims C03,C07] [--max-lean N] [--skip-cleanup]
        [--permission-mode auto] [--effort high] [--dry-run]
    python scripts/run_math_v5.py --usage-only SESSION_ID --out usage.json

What it does
  1. builds the audit prompt for the given paper path (the path is the only
     thing that changes between papers);
  2. turns .claude/agents/math-v5-*.md into an --agents file with the profile's
     model for each role;
  3. runs `claude -p` and keeps the event stream in <audit_dir>/logs/;
  4. reads the session transcripts and writes <audit_dir>/logs/usage-<tag>.json:
     tokens and estimated cost per role and per model, wall time, and the
     outcome counts from the report.

Permissions: the default is --permission-mode auto (Claude Code's classifier
decides each tool call). Pass --permission-mode bypassPermissions yourself if
you want the unattended behaviour of scripts/batch-verify-math.sh.

On Windows run with PYTHONUTF8=1.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import signal
import subprocess
import threading
import sys
import time
from pathlib import Path
from typing import Any, Dict, List, Optional

sys.path.insert(0, str(Path(__file__).resolve().parent))
import math_v5_audit as audit  # noqa: E402  (same directory: workspace root, Lean project)

# HERE is the directory holding scripts/: the repo root in Wittgenstein, or the
# math-verifier-v5 pack in paperena-agent. In a pack the skills and role agents
# live in plugin/ and are loaded with --plugin-dir; in a repo they live in
# .claude/ and are picked up from the working directory.
HERE = Path(__file__).resolve().parent.parent
PLUGIN_DIR = HERE / "plugin"
PACK_MODE = (PLUGIN_DIR / "agents").is_dir()
AGENTS_DIR = PLUGIN_DIR / "agents" if PACK_MODE else HERE / ".claude" / "agents"
SKILL = "math-verifier-v5:orchestrate-math-v5" if PACK_MODE else "orchestrate-math-v5"
SKILL_FALLBACK = ("; if no skill of that name is listed, use `orchestrate-math-v5`, or read "
                  f"{PLUGIN_DIR / 'skills' / 'orchestrate-math-v5' / 'SKILL.md'} and follow it") if PACK_MODE else ""
RUNNER = HERE / "runner"
AUDIT_SCRIPT = Path(__file__).resolve().parent / "math_v5_audit.py"
PY = "python3" if PACK_MODE else "python"   # the pack targets macOS/Linux, where `python` may not exist
ROLES = ("statement-auditor", "adversary", "prover", "cleanup")
PROFILES = HERE / "configs" / "math-v5-profiles.json"
# Relative price of a token class against an uncached input token. Used only to
# split a model's billed cost between the roles that used that model.
WEIGHTS = {"input": 1.0, "cache_read": 0.1, "cache_write": 1.25, "output": 5.0}


def read(p: Path) -> str:
    return p.read_bytes().decode("utf-8")


def parse_agent(path: Path) -> Dict[str, str]:
    text = read(path)
    m = re.match(r"---\r?\n(.*?)\r?\n---\r?\n(.*)", text, re.S)
    if not m:
        raise SystemExit(f"{path}: no frontmatter")
    meta = {}
    for ln in m.group(1).splitlines():
        if ":" in ln:
            k, v = ln.split(":", 1)
            meta[k.strip()] = v.strip()
    meta["prompt"] = m.group(2).strip()
    return meta


def build_prompt(paper: Path, report: Path, a: argparse.Namespace, profile: Dict[str, str]) -> str:
    flags = []
    if a.tag:
        flags.append(f"--tag={a.tag}")
    if a.claims:
        flags.append(f"--claims={a.claims}")
    if a.max_lean is not None:
        flags.append(f"--max-lean={a.max_lean}")
    if a.skip_cleanup:
        flags.append("--skip-cleanup")
    roles = "\n".join(f"  - math-v5-{r}: model {profile[r]}" for r in ROLES)
    first = ""
    if a.claims:
        first = (f"\nThis is a restricted run: build the whole claim inventory, then take ONLY "
                 f"{a.claims} through statement, audit, proof and verdict. Give every other claim the "
                 "audit_status UNSETTLED with reasoning 'not in scope of this run'.\n")
    return f"""You are the orchestrator for a Lean-based mathematical audit of a paper.

Run the orchestrate-math-v5 skill (Skill tool, skill="{SKILL}"{SKILL_FALLBACK}) with:

  orchestrate-math-v5 "{paper}" {' '.join(flags)}

Goal: verify the mathematical claims in that paper, not formalize the entire paper.

1. Extract every mathematical claim into the claim inventory (claims.json -> claims.md):
   theorem / lemma / proposition / equation / inequality / derivation / complexity claim /
   load-bearing proof step; exact location by line range, assumptions, definitions,
   dependencies; classified FORMALIZABLE (YES), PARTIALLY, or NOT (NO); implicit assumptions,
   ambiguity, notation conflicts and possible vacuity noted.
2. For each formalizable claim, one separate Lean file with one frozen statement.
   Do not merge unrelated claims.
3. Prefer Mathlib definitions; define and document anything non-standard.
4. For each claim produce exactly one of PROVED (Lean compiles AND the statement is
   faithful), REFUTED (Lean or a verified counterexample), ASSUMPTION-GAP (name the
   missing or ambiguous hypothesis), NOT FORMALIZABLE (concrete reason) - or the
   informal-review statuses the skill defines.
5. Use the subagents the skill names for proof search, adversarial review and cleanup,
   and require the independent statement auditor to pass every statement before any
   proof search on it. That audit replaces human approval of the translations: this
   run is unattended, do not stop to ask for approval.
{first}
MATH_V5_HOME = {HERE}
Wherever the skill or an agent definition writes $MATH_V5_HOME, it means that directory
(it is also set in the environment). Every mechanical step is
`{PY} "{AUDIT_SCRIPT}" <subcommand> ...`.

The role agents are configured for this run as:
{roles}
Spawn them by subagent_type and do not override their model.

Follow the skill exactly, including its reading rules: read the manuscript and the audit
directory you create, and no other file in the paper's directory.

THE RUN IS NOT COMPLETE UNTIL THIS FILE EXISTS:

  {report}

It is written by `{PY} "{AUDIT_SCRIPT}" report`, never by hand. A claim that
could not be settled is a normal, reportable outcome and never a reason to stop. If a
subagent gives up, that is its verdict for those claims: record it and continue. End
with a five-line summary: claims by status, findings, verdict, anything that went
wrong in the pipeline itself."""


# --------------------------------------------------------------------------- usage
def find_transcripts(session_id: str) -> List[Path]:
    # A managed run (Feedback-Sources) gives the session a private CLAUDE_CONFIG_DIR.
    root = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude") / "projects"
    out: List[Path] = []
    for main in root.glob(f"*/{session_id}.jsonl"):
        out.append(main)
        out += sorted((main.parent / session_id / "subagents").glob("agent-*.jsonl"))
    return out


def transcript_usage(path: Path) -> Dict[str, Any]:
    """Final usage per assistant message (deduplicated by message id)."""
    msgs: Dict[str, Dict[str, Any]] = {}
    tool_calls = 0
    first_ts = last_ts = None
    for ln in path.open(encoding="utf-8"):
        try:
            o = json.loads(ln)
        except json.JSONDecodeError:
            continue
        ts = o.get("timestamp")
        if ts:
            first_ts = first_ts or ts
            last_ts = ts
        if o.get("type") != "assistant":
            continue
        m = o.get("message", {})
        u = m.get("usage") or {}
        if m.get("id"):
            msgs[m["id"]] = {"model": m.get("model"), "input": u.get("input_tokens", 0),
                             "cache_read": u.get("cache_read_input_tokens", 0),
                             "cache_write": u.get("cache_creation_input_tokens", 0),
                             "output": u.get("output_tokens", 0)}
        tool_calls += sum(1 for c in m.get("content", []) if c.get("type") == "tool_use")
    return {"messages": list(msgs.values()), "tool_calls": tool_calls, "first": first_ts, "last": last_ts}


def collect_usage(session_id: str, result_event: Optional[Dict[str, Any]]) -> Dict[str, Any]:
    by_role: Dict[str, Dict[str, Any]] = {}
    by_model_tokens: Dict[str, Dict[str, float]] = {}
    agents: List[Dict[str, Any]] = []
    for path in find_transcripts(session_id):
        role, meta = "orchestrator", {}
        mp = path.with_name(path.name.replace(".jsonl", ".meta.json"))
        if path.name.startswith("agent-"):
            if mp.exists():
                meta = json.loads(read(mp))
            role = (meta.get("agentType") or "subagent").replace("math-v5-", "")
        tu = transcript_usage(path)
        acc = {"input": 0, "cache_read": 0, "cache_write": 0, "output": 0}
        models = set()
        for m in tu["messages"]:
            if not m["model"] or m["model"].startswith("<"):
                continue
            models.add(m["model"])
            for k in acc:
                acc[k] += m[k]
            mt = by_model_tokens.setdefault(m["model"], {})
            key = (role, m["model"])
            mt[role] = mt.get(role, 0.0) + sum(WEIGHTS[k] * m[k] for k in acc)
            _ = key
        r = by_role.setdefault(role, {"agent_calls": 0, "api_calls": 0, "tool_calls": 0, "models": [],
                                      "input": 0, "cache_read": 0, "cache_write": 0, "output": 0})
        r["agent_calls"] += 1
        r["api_calls"] += len(tu["messages"])
        r["tool_calls"] += tu["tool_calls"]
        r["models"] = sorted(set(r["models"]) | models)
        for k in acc:
            r[k] += acc[k]
        if role != "orchestrator":
            agents.append({"role": role, "description": meta.get("description"), "models": sorted(models),
                           "api_calls": len(tu["messages"]), "tool_calls": tu["tool_calls"], **acc,
                           "started": tu["first"], "ended": tu["last"]})
    model_usage = (result_event or {}).get("modelUsage") or {}
    # Split each model's billed cost between roles in proportion to weighted tokens.
    for role, r in by_role.items():
        r["total_tokens"] = r["input"] + r["cache_read"] + r["cache_write"] + r["output"]
        cost, known = 0.0, True
        for model, shares in by_model_tokens.items():
            if role not in shares:
                continue
            billed = model_usage.get(model, {}).get("costUSD")
            if billed is None:
                known = False
                continue
            cost += billed * shares[role] / max(1e-9, sum(shares.values()))
        r["cost_usd_est"] = round(cost, 4) if known else None
    total = {k: sum(r[k] for r in by_role.values()) for k in ("input", "cache_read", "cache_write", "output", "total_tokens")}
    return {
        "session_id": session_id, "by_role": by_role, "agents": agents, "total_tokens": total,
        "by_model": {m: {"input": v.get("inputTokens"), "output": v.get("outputTokens"),
                         "cache_read": v.get("cacheReadInputTokens"), "cache_write": v.get("cacheCreationInputTokens"),
                         "cost_usd": v.get("costUSD")} for m, v in model_usage.items()},
        "total_cost_usd": (result_event or {}).get("total_cost_usd"),
        "duration_s": round(((result_event or {}).get("duration_ms") or 0) / 1000, 1),
        "num_turns": (result_event or {}).get("num_turns"),
        "subagent_stats": (result_event or {}).get("subagent_stats"),
        "permission_denials": len((result_event or {}).get("permission_denials") or []),
        "terminal_reason": (result_event or {}).get("terminal_reason"),
        "cost_note": "cost_usd is Claude Code's own list-price figure (a subscription is not billed per token); "
                     "per-role cost splits each model's figure by weighted tokens.",
    }


def outcome(report_path: Path) -> Optional[Dict[str, Any]]:
    if not report_path.exists():
        return None
    r = json.loads(read(report_path))
    st: Dict[str, int] = {}
    for x in r.get("results", []):
        s = (x.get("audit") or {}).get("audit_status", "?")
        st[s] = st.get(s, 0) + 1
    return {"verdict": r.get("verdict"), "verdict_confidence": r.get("verdict_confidence"),
            "claims": len(r.get("results", [])), "findings": len(r.get("findings", [])),
            "by_audit_status": st, "totals": r.get("totals"), "report_problems": r.get("report_problems")}


def kill_session(proc: "subprocess.Popen[bytes]") -> None:
    """Stop the session and everything it started (it leads its own process group on POSIX)."""
    if os.name == "nt":
        if proc.poll() is None:
            subprocess.run(["taskkill", "/PID", str(proc.pid), "/T", "/F"], capture_output=True)
        return
    for sig in (signal.SIGTERM, signal.SIGKILL):
        try:
            os.killpg(proc.pid, sig)
        except (ProcessLookupError, PermissionError):
            return
        time.sleep(1.0)


# --------------------------------------------------------------------------- main
def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paper", nargs="?")
    ap.add_argument("--tag", default="")
    ap.add_argument("--profile", default=None)
    ap.add_argument("--orchestrator-model", default=None)
    ap.add_argument("--role-model", action="append", default=[], metavar="ROLE=MODEL")
    ap.add_argument("--claims", default=None)
    ap.add_argument("--max-lean", type=int, default=None)
    ap.add_argument("--skip-cleanup", action="store_true")
    ap.add_argument("--extra", default=None, help="extra instruction appended to the prompt (e.g. how to extend a finished run)")
    ap.add_argument("--effort", default=None)
    ap.add_argument("--permission-mode", default=None,
                    help="default: acceptEdits with runner/runner-settings.json's allowlist in a pack, else auto")
    ap.add_argument("--max-budget-usd", type=float, default=None)
    ap.add_argument("--isolated", action="store_true",
                    help="start Claude with --setting-sources '' --strict-mcp-config: no user or project "
                         "settings, no CLAUDE.md, no MCP server but the ones passed here")
    ap.add_argument("--timeout-min", type=int, default=480)
    ap.add_argument("--force", action="store_true", help="run even if the report already exists")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--usage-only", metavar="SESSION_ID", help="recompute usage for a finished session")
    ap.add_argument("--out", default=None)
    a = ap.parse_args()

    if a.usage_only:
        u = collect_usage(a.usage_only, None)
        text = json.dumps(u, indent=2)
        Path(a.out).write_text(text, encoding="utf-8") if a.out else print(text)
        return
    if not a.paper:
        ap.error("PAPER is required")

    paper = Path(a.paper).resolve()
    if not paper.is_file():
        raise SystemExit(f"no such paper: {paper}")
    cfg = json.loads(read(PROFILES))
    pname = a.profile or cfg["default"]
    if pname not in cfg["profiles"]:
        raise SystemExit(f"unknown profile {pname!r}; have {sorted(cfg['profiles'])}")
    profile = {k: v for k, v in cfg["profiles"][pname].items() if k != "description"}
    if a.orchestrator_model:
        profile["orchestrator"] = a.orchestrator_model
    for item in a.role_model:
        role, _, model = item.partition("=")
        if role not in ROLES or not model:
            raise SystemExit(f"--role-model wants ROLE=MODEL with ROLE in {ROLES}")
        profile[role] = model

    # Same naming rule as batch-verify-math.sh / evaluate_verifier.compose_task_tag:
    # the skill name is part of the tag, so the scorers find the report with
    # --tag orchestrate-math-v5[-<tag>].
    tag = f"orchestrate-math-v5-{a.tag}" if a.tag else "orchestrate-math-v5"
    a.tag = tag
    # Short directory name: workspace paper directories are ~180 characters and
    # Windows caps a path at 260. Must match math_v5_audit.py:audit_dir_for().
    audit_dir = paper.parent / ("math-audit-" + tag.replace("orchestrate-math-", "", 1))
    report = paper.parent / f"{paper.stem}_verified_math-{tag}.json"
    logs = audit_dir / "logs"
    suffix = ""
    if report.exists() and not a.force and not a.dry_run:
        raise SystemExit(f"report exists: {report} (use --force to resume/redo, or another --tag)")

    agents = {}
    for role in ROLES:
        meta = parse_agent(AGENTS_DIR / f"math-v5-{role}.md")
        # Agents read other skill files with the Read tool, which does not expand
        # variables: give them the absolute path.
        body = meta["prompt"].replace("$MATH_V5_HOME", str(HERE))
        agents[f"math-v5-{role}"] = {"description": meta["description"], "prompt": body, "model": profile[role]}
    prompt = build_prompt(paper, report, a, profile)
    if a.extra:
        prompt += "\n\nAdditional instruction for this run:\n" + a.extra

    claude = shutil.which("claude")
    if not claude:
        raise SystemExit("Claude Code CLI ('claude') not found on PATH")
    logs.mkdir(parents=True, exist_ok=True)
    agents_file = logs / f"agents{suffix}.json"
    agents_file.write_text(json.dumps(agents, indent=2), encoding="utf-8")
    # The CLI is launched through a .cmd shim on Windows, where cmd.exe eats `^`
    # (and mangles other metacharacters) in arguments. SPOT directory names carry
    # LaTeX, so the path on the command line must be a plain one.
    agents_cli = audit.LEAN_PROJECT.parent / ".v5_agents" / f"agents-{os.getpid()}.json"
    agents_cli.parent.mkdir(parents=True, exist_ok=True)
    agents_cli.write_text(json.dumps(agents, indent=2), encoding="utf-8")
    (logs / f"prompt{suffix}.txt").write_text(prompt, encoding="utf-8")
    settings = RUNNER / "runner-settings.json"
    # $MATH_V5_MCP_CONFIG overrides the pack's MCP config for a machine where
    # lean-lsp-mcp is not on PATH (e.g. one that runs it through uvx).
    mcp = Path(os.environ["MATH_V5_MCP_CONFIG"]) if os.environ.get("MATH_V5_MCP_CONFIG") else RUNNER / "mcp-lean.json"
    perm = a.permission_mode or ("acceptEdits" if settings.exists() else "auto")
    cmd = [claude, "-p", "--model", profile["orchestrator"], "--permission-mode", perm,
           "--output-format", "stream-json", "--verbose", "--agents", str(agents_cli)]
    if a.isolated:
        cmd += ["--setting-sources", "", "--strict-mcp-config"]
    if PACK_MODE:
        cmd += ["--plugin-dir", str(PLUGIN_DIR)]
    if settings.exists():
        # -p denies every tool not allowed up front; acceptEdits alone leaves Bash
        # and the Lean MCP denied and the run silently degrades to informal review.
        cmd += ["--settings", str(settings)]
    if mcp.exists():
        cmd += ["--mcp-config", str(mcp)]
    if a.effort:
        cmd += ["--effort", a.effort]
    if a.max_budget_usd is not None:
        cmd += ["--max-budget-usd", str(a.max_budget_usd)]

    print(f"paper:    {paper}\nprofile:  {pname}  {json.dumps(profile)}\nreport:   {report}\naudit:    {audit_dir}")
    if a.dry_run:
        print("\ncommand:  " + " ".join(cmd) + "  < prompt\n\n" + prompt)
        return

    stream = logs / f"stream{suffix}.jsonl"
    env = dict(os.environ, PYTHONUTF8="1", CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS="0", MATH_V5_HOME=str(HERE))
    elan = Path.home() / ".elan" / "bin"
    if elan.is_dir():
        env["PATH"] = str(elan) + os.pathsep + env.get("PATH", "")
    env.setdefault("UV_HTTP_TIMEOUT", "900")   # lean-lsp-mcp's 30 s default is too short
    t0 = time.time()
    result_event: Optional[Dict[str, Any]] = None
    session_id = None
    with stream.open("ab") as log:
        proc = subprocess.Popen(cmd, cwd=str(audit.workspace_root()), env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT, start_new_session=(os.name != "nt"))
        assert proc.stdin and proc.stdout
        proc.stdin.write(prompt.encode("utf-8"))
        proc.stdin.close()
        timed_out = threading.Event()

        def stop_session() -> None:
            # A watchdog, not a check between events: a silent session must stop too.
            timed_out.set()
            kill_session(proc)

        watchdog = threading.Timer(a.timeout_min * 60, stop_session)
        watchdog.daemon = True
        watchdog.start()
        try:
            for raw in proc.stdout:
                log.write(raw)
                log.flush()
                try:
                    ev = json.loads(raw.decode("utf-8", "replace"))
                except json.JSONDecodeError:
                    continue
                session_id = ev.get("session_id") or session_id
                if ev.get("type") == "result":
                    result_event = ev
                elif (ev.get("type") == "system" and ev.get("subtype") == "task_started"
                      and ev.get("task_type") == "local_agent"):
                    print(f"  [{int(time.time() - t0):>5}s] agent {ev.get('subagent_type')}: {ev.get('description')}", flush=True)
        finally:
            code = proc.wait()
            watchdog.cancel()
            kill_session(proc)   # MCP servers and Lean processes the session left behind
            if timed_out.is_set():
                print(f"TIMEOUT: stopped the session after {a.timeout_min} min", flush=True)

    usage: Dict[str, Any] = collect_usage(session_id, result_event) if session_id else {}
    usage.update({"paper": str(paper), "tag": tag, "profile": pname, "models": profile,
                  "scope": {"claims": a.claims, "max_lean": a.max_lean, "skip_cleanup": a.skip_cleanup},
                  "exit_code": code, "wall_s": round(time.time() - t0, 1), "outcome": outcome(report),
                  "final_message": ((result_event or {}).get("result") or "")[-3000:]})
    # One usage file per session: a resumed run adds a file, and
    # scripts/math_v5_cost_report.py sums them per tag.
    out = Path(a.out) if a.out else logs / f"usage-{time.strftime('%Y%m%d-%H%M%S')}.json"
    out.write_text(json.dumps(usage, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nexit {code} after {usage['wall_s']}s; usage -> {out}")
    if usage.get("by_role"):
        print(f"{'role':<20}{'calls':>6}{'tokens':>12}{'output':>10}{'est. $':>9}")
        for role, r in sorted(usage["by_role"].items(), key=lambda kv: -kv[1]["total_tokens"]):
            print(f"{role:<20}{r['agent_calls']:>6}{r['total_tokens']:>12,}{r['output']:>10,}{(r['cost_usd_est'] or 0):>9.2f}")
        print(f"{'TOTAL':<20}{'':>6}{usage['total_tokens']['total_tokens']:>12,}{usage['total_tokens']['output']:>10,}"
              f"{(usage.get('total_cost_usd') or 0):>9.2f}")
    print("outcome:", json.dumps(usage["outcome"]))
    sys.exit(0 if report.exists() else 1)


if __name__ == "__main__":
    main()
