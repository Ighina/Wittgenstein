#!/usr/bin/env python3
"""Mechanical half of orchestrate-math-v5 (claim-level Lean audit).

Everything an agent could get wrong by hand, and nothing that needs judgement:

  init          create the audit directory + Lean work directory, print paths
  claims-check  validate audit/claims.json (schema, verbatim quotes, dependency
                graph, coverage of labelled results), render audit/claims.md
  freeze        freeze one Lean statement file: compile it, hash it, register it
  scaffold      create the proof file for a frozen claim (frozen bytes + free area)
  verify        the Lean verdict for one claim, from the compiler and nothing else
  status        manifest summary
  report        assemble <paper>_verified_math[-tag].json in the v1 schema from
                claims.json + manifest + verdicts.json, plus findings.md and
                reports/verification_report.md; archive the Lean files

Design (adapted from Scott Armstrong's LeanAutoformalizationSkills — statement
freezing, two-key PROVED — to claim auditing):

  * A claim is frozen as `def claim : Prop := ...` in namespace PaperAudit.<ID>,
    in a file that contains no proof at all. The whole file is hashed.
  * The proof file starts with those exact bytes, then a separator, then
    anything the prover likes, ending in ONE of
        theorem proved  : claim   := ...
        theorem refuted : ¬ claim := ...
    so proving and refuting are the same mechanical check, and the frozen
    statement cannot drift while someone hunts for something that compiles.
  * `verify` appends `example : claim := proved` / `example : ¬ claim := refuted`
    and `#print axioms`, runs `lake env lean`, and reads the result.

Run from the repo root. On Windows prefix with PYTHONUTF8=1.
"""

from __future__ import annotations

import argparse
import contextlib
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path
from typing import Any, Dict, Iterator, List, Optional, Tuple

HERE = Path(__file__).resolve().parent          # the scripts directory


def workspace_root() -> Path:
    """The directory holding MATH_VERIFICATION/ (the shared Lean project).

    $MATH_VERIFIER_ROOT, else the nearest ancestor of this script that already
    contains MATH_VERIFICATION/, else the parent of the directory holding
    scripts/ (the repo root, or the checkout around a math-verifier-v5 pack).
    Same rule as the v1 pack's runner/paths.py."""
    env = os.environ.get("MATH_VERIFIER_ROOT")
    if env:
        return Path(env).resolve()
    for d in HERE.parents:
        if (d / "MATH_VERIFICATION").is_dir():
            return d
    pack = HERE.parent
    return pack.parent if (pack / "plugin").is_dir() else pack


def lean_project() -> Path:
    """$LEAN_PROJECT names the project; else the first that exists of Paper
    (this repo's) and SmokeTest (the v1 pack's)."""
    base = workspace_root() / "MATH_VERIFICATION"
    name = os.environ.get("LEAN_PROJECT")
    if name:
        return base / name
    for cand in ("Paper", "SmokeTest"):
        if (base / cand).is_dir():
            return base / cand
    return base / "Paper"


LEAN_PROJECT = lean_project()
SEPARATOR = "-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/{cid}.lean): DO NOT EDIT ===="
STANDARD_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}

CLAIM_TYPES = {
    "THEOREM", "LEMMA", "PROPOSITION", "COROLLARY", "EQUATION", "INEQUALITY",
    "DERIVATION", "PROOF_STEP", "COMPLEXITY_BOUND", "ALGORITHM_GUARANTEE",
    "DEFINITION", "APPLICATION", "MATHEMATICAL_MODEL",
}
FORMALIZABLE = {"YES", "PARTIALLY", "NO"}
TARGETS = {"lean", "python", "informal", "citation"}
AUDIT_STATUSES = {
    "PROVED", "REFUTED", "ASSUMPTION_GAP", "NOT_FORMALIZABLE", "UNSETTLED",
    "REVIEWED_OK", "REVIEWED_ERROR",
}
# audit_status -> v1 status. ASSUMPTION_GAP and the REVIEWED_* pair are decided
# by the verdict's own error_detected flag (see cmd_report).
V1_STATUS = {
    "PROVED": "NO_ERROR", "REFUTED": "ERROR_DETECTED", "REVIEWED_OK": "NO_ERROR",
    "REVIEWED_ERROR": "ERROR_DETECTED", "NOT_FORMALIZABLE": "UNVERIFIABLE",
    "UNSETTLED": "UNVERIFIABLE",
}


# --------------------------------------------------------------------------- utils
def die(msg: str, code: int = 1) -> None:
    print(f"ERROR: {msg}", file=sys.stderr)
    sys.exit(code)


def read(p: Path) -> str:
    return p.read_bytes().decode("utf-8")


def write(p: Path, text: str) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(text.encode("utf-8"))


def load_json(p: Path, default: Any = None) -> Any:
    if not p.exists():
        if default is not None:
            return default
        die(f"missing {p}")
    return json.loads(read(p))


def dump_json(p: Path, data: Any) -> None:
    write(p, json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def slug(text: str, limit: int = 40) -> str:
    s = re.sub(r"[^A-Za-z0-9]+", "", text.title())
    return s[:limit] or "X"


def code_mask(text: str) -> str:
    """Blank Lean comments and string literals, keeping offsets (lexer-sized)."""
    out = list(text)
    i, n = 0, len(text)

    def blank(a: int, b: int) -> None:
        for k in range(a, b):
            if out[k] != "\n":
                out[k] = " "

    while i < n:
        if text.startswith("--", i):
            j = text.find("\n", i)
            j = n if j < 0 else j
            blank(i, j)
            i = j
        elif text.startswith("/-", i):
            a, depth, i = i, 1, i + 2
            while i < n and depth:
                if text.startswith("/-", i):
                    depth, i = depth + 1, i + 2
                elif text.startswith("-/", i):
                    depth, i = depth - 1, i + 2
                else:
                    i += 1
            blank(a, i)
        elif text[i] == '"':
            a, i = i, i + 1
            while i < n and text[i] != '"':
                i += 2 if text[i] == "\\" else 1
            i = min(i + 1, n)
            blank(a, i)
        else:
            i += 1
    return "".join(out)


def _try_lock(fh: Any) -> bool:
    try:
        if os.name == "nt":
            import msvcrt
            fh.seek(0)
            msvcrt.locking(fh.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl
            fcntl.flock(fh.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        return True
    except OSError:
        return False


@contextlib.contextmanager
def held_lock(paths: List[Path], wait_s: float, poll_s: float) -> Iterator[Path]:
    """Hold an OS lock on the first free file of `paths` (one path = a mutex,
    several = a counting semaphore). The OS drops the lock when the process
    dies, so a killed run never leaves a stale one."""
    t0 = time.time()
    while True:
        for p in paths:
            p.parent.mkdir(parents=True, exist_ok=True)
            fh = open(p, "a+b")
            if _try_lock(fh):
                try:
                    yield p
                finally:
                    fh.close()
                return
            fh.close()
        if time.time() - t0 > wait_s:
            raise TimeoutError(f"lock wait exceeded {wait_s}s: {paths[0].parent}")
        time.sleep(poll_s)


class Ctx:
    """Paths for one audit run, recovered from audit/run.json."""

    def __init__(self, audit_dir: Path) -> None:
        self.dir = audit_dir.resolve()
        self.run = load_json(self.dir / "audit" / "run.json")
        self.paper = Path(self.run["paper_path"])
        self.work = Path(self.run["lean_work_dir"])
        self.manifest_path = self.dir / "audit" / "manifest.json"

    def manifest(self) -> Dict[str, Any]:
        return load_json(self.manifest_path, {"schema_version": 1, "claims": {}})

    def save_manifest(self, m: Dict[str, Any]) -> None:
        dump_json(self.manifest_path, m)

    def update_manifest(self, fn: Any) -> Dict[str, Any]:
        """Read-modify-write under a lock. Several freeze/verify processes run at
        once (two provers, a batch freeze); each compiles for minutes between
        reading and writing, so an unlocked write drops the others' entries."""
        with held_lock([self.manifest_path.with_suffix(".lock")], wait_s=120, poll_s=0.2):
            m = self.manifest()
            fn(m)
            self.save_manifest(m)
            return m

    def claims(self) -> List[Dict[str, Any]]:
        data = load_json(self.dir / "audit" / "claims.json")
        return data["claims"] if isinstance(data, dict) else data


def lean_env() -> Dict[str, str]:
    """Environment of `lake env`, cached: lake's own start-up costs ~17 s per call
    on this project, and `lean` with LEAN_PATH set does the same job."""
    cache = LEAN_PROJECT.parent / ".v5_lean_env.json"
    manifest = LEAN_PROJECT / "lake-manifest.json"
    stamp = manifest.stat().st_mtime if manifest.exists() else 0
    if cache.exists():
        data = json.loads(read(cache))
        if data.get("stamp") == stamp and data.get("LEAN_PATH"):
            return dict(os.environ, LEAN_PATH=data["LEAN_PATH"])
    p = subprocess.run(["lake", "env", "printenv", "LEAN_PATH"], cwd=str(LEAN_PROJECT), capture_output=True, timeout=300)
    lean_path = p.stdout.decode("utf-8", "replace").strip()
    if p.returncode != 0 or not lean_path:
        raise FileNotFoundError("lake env failed")
    dump_json(cache, {"stamp": stamp, "LEAN_PATH": lean_path})
    return dict(os.environ, LEAN_PATH=lean_path)


def lean_jobs() -> int:
    try:
        return max(1, int(os.environ.get("MATH_V5_LEAN_JOBS", "2")))
    except ValueError:
        return 2


def kill_tree(pid: int) -> None:
    """`lean` on PATH is the elan shim; the real compiler is its child and
    survives a plain kill of the shim on Windows."""
    if os.name == "nt":
        subprocess.run(["taskkill", "/PID", str(pid), "/T", "/F"], capture_output=True)
    else:
        try:
            os.killpg(os.getpgid(pid), 9)
        except OSError:
            pass


def run_lean(path: Path, timeout: int = 900) -> Tuple[int, str]:
    """Compile one file against the shared project. Returns (exit, combined output).

    At most MATH_V5_LEAN_JOBS (default 2) compiles run at once on the whole
    machine, across every audit run: a compile that imports Mathlib holds
    several GB, and a dozen at once exhausts memory. The wait for a slot is not
    counted against `timeout`."""
    try:
        env = lean_env()
    except (FileNotFoundError, subprocess.SubprocessError):
        return 127, "lean/lake not found on PATH or `lake env` failed (see docs/math-verification.md)"
    slots = [LEAN_PROJECT.parent / ".v5_lean_slots" / f"slot{i}.lock" for i in range(lean_jobs())]
    try:
        with held_lock(slots, wait_s=4 * 3600, poll_s=2.0):
            try:
                p = subprocess.Popen(["lean", str(path)], cwd=str(LEAN_PROJECT), env=env,
                                     stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                     start_new_session=(os.name != "nt"))
            except (FileNotFoundError, OSError):
                return 127, "lean not found on PATH (see docs/math-verification.md)"
            try:
                raw, _ = p.communicate(timeout=timeout)
            except subprocess.TimeoutExpired:
                kill_tree(p.pid)
                p.communicate()
                return 124, f"TIMEOUT after {timeout}s"
            except BaseException:
                kill_tree(p.pid)
                raise
    except TimeoutError:
        return 125, "no Lean compile slot became free (another run is holding them; see MATH_V5_LEAN_JOBS)"
    out = raw.decode("utf-8", errors="replace")
    return p.returncode, out.replace(str(path), path.name)


def lean_errors(output: str) -> List[str]:
    return [ln for ln in output.splitlines() if re.search(r":\d+:\d+: error", ln) or ln.startswith("error:")]


# --------------------------------------------------------------------------- init
def cmd_init(a: argparse.Namespace) -> None:
    paper = Path(a.paper).resolve()
    if not paper.is_file():
        die(f"no such paper: {paper}")
    tag = a.tag or ""
    name = paper.stem
    # Short name on purpose: workspace paper directories are ~180 characters and
    # Windows caps a path at 260. Must match run_math_v5.py.
    audit_dir = paper.parent / ("math-audit-" + tag.replace("orchestrate-math-", "", 1) if tag else "math-audit")
    report = paper.parent / (f"{name}_verified_math-{tag}.json" if tag else f"{name}_verified_math.json")
    existing = audit_dir / "audit" / "run.json"
    old = load_json(existing) if existing.exists() else {}
    # The Lean work directory of a run that already exists is kept as recorded.
    # A new one is keyed on the paper's directory name plus a hash of its path:
    # SPOT ids ("0040-…") are unique on their own, dated slugs ("2026-08-24-…")
    # are not.
    key = old.get("run_key") or ("P" + slug(paper.parent.name, 12) + (slug(tag, 40) if tag else "")
                                 + "H" + sha(str(paper.parent).encode("utf-8"))[:8])
    work = Path(old["lean_work_dir"]) if old.get("lean_work_dir") else LEAN_PROJECT / LEAN_PROJECT.name / "Audit" / key
    for d in ("audit", "checks", "reports", "lean"):
        (audit_dir / d).mkdir(parents=True, exist_ok=True)
    for d in ("Claims", "Proofs"):
        (work / d).mkdir(parents=True, exist_ok=True)
    text = read(paper)
    run = {
        "pipeline": "orchestrate-math-v5", "tag": tag, "paper_path": str(paper),
        "paper_name": name, "paper_sha256": sha(text.encode("utf-8")),
        "paper_lines": text.count("\n") + 1, "audit_dir": str(audit_dir),
        "report_path": str(report), "lean_project": str(LEAN_PROJECT),
        "lean_work_dir": str(work), "run_key": key,
        "lean_project_ready": any((LEAN_PROJECT / f).exists() for f in ("lakefile.toml", "lakefile.lean")),
    }
    if old:
        if old.get("paper_sha256") != run["paper_sha256"]:
            die("audit dir belongs to a different revision of the paper; use another --tag")
        run["resumed"] = True
    dump_json(existing, run)
    have = sorted(p.name for p in (audit_dir / "audit").glob("*") if p.name != "run.json")
    run["existing_artefacts"] = have
    print(json.dumps(run, indent=2, ensure_ascii=False))


# --------------------------------------------------------------------------- claims
def lines_text(paper_lines: List[str], span: Any) -> Optional[str]:
    if (not isinstance(span, list) or len(span) != 2 or not all(isinstance(x, int) for x in span)
            or span[0] < 1 or span[1] < span[0] or span[1] > len(paper_lines)):
        return None
    return "\n".join(paper_lines[span[0] - 1: span[1]])


def cmd_claims_check(a: argparse.Namespace) -> None:
    ctx = Ctx(Path(a.audit_dir))
    path = ctx.dir / "audit" / "claims.json"
    data = load_json(path)
    claims = data["claims"] if isinstance(data, dict) else data
    paper_text = read(ctx.paper)
    paper_lines = paper_text.split("\n")
    errors: List[str] = []
    warnings: List[str] = []
    ids: Dict[str, Dict[str, Any]] = {}
    per_type: Dict[str, int] = {}

    for n, c in enumerate(claims):
        cid = c.get("claim_id")
        lab = f"claims[{n}] ({cid})"
        if not isinstance(cid, str) or not re.fullmatch(r"C\d{2,3}", cid):
            errors.append(f"{lab}: claim_id must look like C01")
            continue
        if cid in ids:
            errors.append(f"{lab}: duplicate claim_id")
        ids[cid] = c
        t = c.get("type")
        if t not in CLAIM_TYPES:
            errors.append(f"{lab}: type {t!r} not in {sorted(CLAIM_TYPES)}")
            t = "EQUATION"
        if c.get("formalizable") not in FORMALIZABLE:
            errors.append(f"{lab}: formalizable must be one of {sorted(FORMALIZABLE)}")
        if c.get("verification_target") not in TARGETS:
            errors.append(f"{lab}: verification_target must be one of {sorted(TARGETS)}")
        for key in ("label", "location", "restatement"):
            if not isinstance(c.get(key), str) or not c[key].strip():
                errors.append(f"{lab}: missing {key}")
        for key in ("assumptions", "definitions", "depends_on", "cited_results", "error_potential"):
            if not isinstance(c.get(key, []), list):
                errors.append(f"{lab}: {key} must be a list")
        stmt = lines_text(paper_lines, c.get("statement_lines"))
        if stmt is None:
            errors.append(f"{lab}: statement_lines must be [first,last], 1-based, inside the paper")
        else:
            # The verbatim text is taken from the file, never from the agent.
            c["content"] = stmt
        if c.get("proof_lines") is not None and lines_text(paper_lines, c.get("proof_lines")) is None:
            errors.append(f"{lab}: proof_lines is not a valid line range")
        q = c.get("key_quote")
        if q and q not in paper_text:
            errors.append(f"{lab}: key_quote is not a substring of the paper (copy it, do not retype it)")
        if c.get("formalizable") == "NO" and c.get("verification_target") == "lean":
            errors.append(f"{lab}: formalizable=NO cannot target lean")
        if c.get("formalizable") != "YES" and not str(c.get("formalizability_note", "")).strip():
            warnings.append(f"{lab}: formalizable={c.get('formalizable')} without formalizability_note")
        # v1-compatible snippet id: <PAPER_NAME>::<TYPE>::<index within type>
        idx = per_type.get(t, 0)
        per_type[t] = idx + 1
        c["snippet_id"] = f"{ctx.run['paper_name']}::{t}::{idx}"

    for cid, c in ids.items():
        for dep in c.get("depends_on", []) or []:
            if dep not in ids:
                errors.append(f"{cid}: depends_on unknown claim {dep}")
    # cycles
    state: Dict[str, int] = {}

    def visit(u: str, stack: List[str]) -> None:
        state[u] = 1
        for v in ids[u].get("depends_on", []) or []:
            if v not in ids:
                continue
            if state.get(v) == 1:
                errors.append("dependency cycle: " + " -> ".join(stack + [u, v]))
            elif state.get(v) is None:
                visit(v, stack + [u])
        state[u] = 2

    for cid in ids:
        if state.get(cid) is None:
            visit(cid, [])

    # Coverage of labelled results / proofs, via the v4 deterministic checker.
    coverage: Dict[str, Any] = {}
    cov_script = HERE / "math_coverage_check.py"
    if cov_script.exists() and not errors:
        snippets = []
        for c in claims:
            body = c.get("content", "")
            proof = lines_text(paper_lines, c.get("proof_lines")) if c.get("proof_lines") else ""
            snippets.append({"snippet_id": c["snippet_id"], "snippet_type": c["type"],
                             "location": c.get("location", ""), "label": c.get("label", ""),
                             "content": body + ("\n" + proof if proof else "")})
        snip_path = ctx.dir / "audit" / "_coverage_snippets.json"
        cov_path = ctx.dir / "audit" / "coverage.json"
        dump_json(snip_path, {"snippets": snippets})
        p = subprocess.run([sys.executable, str(cov_script), str(ctx.paper), str(snip_path),
                            "--out", str(cov_path)], capture_output=True)
        snip_path.unlink(missing_ok=True)
        if p.returncode == 0 and cov_path.exists():
            coverage = load_json(cov_path)
        else:
            warnings.append("coverage check did not run: " + p.stderr.decode("utf-8", "replace")[-300:])

    if not errors:
        dump_json(path, {"claims": claims} if not isinstance(data, dict) else {**data, "claims": claims})
        write(ctx.dir / "audit" / "claims.md", render_claims_md(ctx, claims))
    summary = {
        "ok": not errors, "claims": len(claims), "errors": errors, "warnings": warnings,
        "by_type": per_type,
        "by_target": {t: sum(1 for c in claims if c.get("verification_target") == t) for t in sorted(TARGETS)},
        "coverage_report": str(ctx.dir / "audit" / "coverage.json") if coverage else None,
        "coverage_summary": coverage.get("summary") if isinstance(coverage, dict) else None,
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    sys.exit(0 if not errors else 1)


def render_claims_md(ctx: Ctx, claims: List[Dict[str, Any]]) -> str:
    out = [f"# Claim inventory — {ctx.run['paper_name']}", "",
           f"Source: `{ctx.paper}` (sha256 `{ctx.run['paper_sha256'][:16]}…`). "
           "Generated from `claims.json` by `scripts/math_v5_audit.py claims-check`; edit the JSON, not this file.", "",
           "| id | label | type | formalizable | target | depends on | lines |", "|---|---|---|---|---|---|---|"]
    for c in claims:
        sl = c.get("statement_lines") or ["?", "?"]
        out.append(f"| {c['claim_id']} | {c.get('label','')} | {c.get('type','')} | {c.get('formalizable','')} "
                   f"| {c.get('verification_target','')} | {', '.join(c.get('depends_on') or []) or '—'} | {sl[0]}–{sl[1]} |")
    for c in claims:
        out += ["", f"## {c['claim_id']} — {c.get('label','')}", "",
                f"- **Location:** {c.get('location','')} (statement lines {c.get('statement_lines')}, proof lines {c.get('proof_lines')})",
                f"- **Type:** {c.get('type')} · **Formalizable:** {c.get('formalizable')} · **Target:** {c.get('verification_target')}",
                f"- **Snippet id:** `{c.get('snippet_id')}`", "", "**Verbatim statement**", ""]
        out += ["> " + ln for ln in (c.get("content", "") or "").split("\n")]
        out += ["", "**Precise restatement**", "", c.get("restatement", ""), ""]
        for key, title in (("assumptions", "Assumptions (stated and implicit)"), ("definitions", "Definitions it depends on"),
                           ("depends_on", "Depends on claims"), ("cited_results", "Cited results"),
                           ("error_potential", "Error potential")):
            vals = c.get(key) or []
            if vals:
                out.append(f"**{title}:** " + "; ".join(str(v) for v in vals))
                out.append("")
        for key, title in (("proof_strategy", "Proof strategy"), ("formalizability_note", "Formalizability note")):
            if c.get(key):
                out += [f"**{title}:** {c[key]}", ""]
    return "\n".join(out) + "\n"


# --------------------------------------------------------------------------- freeze
STATEMENT_FORBIDDEN = re.compile(r"\b(sorry|admit|axiom|opaque|unsafe|implemented_by|native_decide|theorem|lemma|instance)\b")
PROOF_FORBIDDEN = re.compile(r"\b(axiom|admit|unsafe|implemented_by|native_decide|opaque)\b")


def claim_paths(ctx: Ctx, cid: str) -> Tuple[Path, Path]:
    return ctx.work / "Claims" / f"{cid}.lean", ctx.work / "Proofs" / f"{cid}.lean"


def static_statement_problems(cid: str, text: str) -> List[str]:
    masked = code_mask(text)
    problems = []
    ns = f"PaperAudit.{cid}"
    if not re.search(rf"^namespace {re.escape(ns)}\s*$", masked, re.M):
        problems.append(f"missing `namespace {ns}`")
    if len(re.findall(r"^\s*(?:noncomputable\s+)?def claim\s*:\s*Prop\s*:=", masked, re.M)) != 1:
        problems.append("must contain exactly one `def claim : Prop :=`")
    bad = sorted(set(STATEMENT_FORBIDDEN.findall(masked)))
    if bad:
        problems.append(f"forbidden in a statement file: {bad} (statements only — no proofs, axioms or instances)")
    if not re.search(r"^import Mathlib", masked, re.M):
        problems.append("must `import Mathlib` (or Mathlib submodules)")
    if "/-" not in text:
        problems.append("missing provenance docstring (paper location + verbatim statement + translation notes)")
    return problems


def compile_statements(ctx: Ctx, texts: Dict[str, str], timeout: int,
                       scratch: Optional[Path] = None, raw: Optional[List[str]] = None) -> Dict[str, Tuple[int, str]]:
    """Elaborate several statement files in ONE Lean process.

    Loading Mathlib dominates a statement compile (minutes, against a second or
    two for the statement itself), so N statements cost one import instead of N.
    Each file's body sits in its own `section`, which scopes its `open`,
    `variable` and `set_option` lines; messages are attributed by line range."""
    if len(texts) == 1 and scratch is None:
        cid = next(iter(texts))
        return {cid: run_lean(claim_paths(ctx, cid)[0], timeout=timeout)}
    imports: List[str] = []
    body: List[str] = []
    spans: List[Tuple[int, int, str]] = []
    for cid, text in texts.items():
        lines = text.replace("\r\n", "\n").split("\n")
        masked = code_mask("\n".join(lines)).split("\n")
        for i, ml in enumerate(masked):
            if re.match(r"import\s+\S", ml):
                if lines[i].strip() not in imports:
                    imports.append(lines[i].strip())
                lines[i] = ""
        body.append(f"section -- {cid}")
        start = len(body)
        body.extend(lines)
        spans.append((start, len(body), cid))
        body.append("end")
    head = len(imports) + 1
    tmp = (scratch or ctx.work / "Claims") / f"_batch_{os.getpid()}.lean"
    write(tmp, "\n".join(imports) + "\n\n" + "\n".join(body) + "\n")
    try:
        code, out = run_lean(tmp, timeout=timeout)
    finally:
        tmp.unlink(missing_ok=True)
    if raw is not None:
        raw.append(out)
    per: Dict[str, List[str]] = {cid: [] for cid in texts}
    stray: List[str] = []
    cur: Optional[str] = None
    for ln in out.splitlines():
        mm = re.match(rf"{re.escape(tmp.name)}:(\d+):(\d+):(.*)$", ln)
        if mm:
            row = int(mm.group(1)) - head            # 1-based row inside `body`
            cur = next((c for s0, s1, c in spans if s0 < row <= s1), None)
            if cur:
                local = row - next(s0 for s0, s1, c in spans if c == cur)
                per[cur].append(f"{cur}.lean:{local}:{mm.group(2)}:{mm.group(3)}")
            else:
                stray.append(ln)
        elif cur:
            per[cur].append(ln)
        else:
            stray.append(ln)
    stray_err = [ln for ln in stray if "error" in ln or ln.startswith("TIMEOUT") or "no Lean compile slot" in ln]
    if code in (124, 125, 127) or stray_err:
        # Nothing can be attributed (bad import, timeout): no claim of the batch is frozen.
        msg = "\n".join(stray) or out
        return {cid: (code or 1, msg) for cid in texts}
    return {cid: (1 if lean_errors("\n".join(msgs)) else 0, "\n".join(msgs)) for cid, msgs in per.items()}


def cmd_freeze(a: argparse.Namespace) -> None:
    ctx = Ctx(Path(a.audit_dir))
    m0 = ctx.manifest()
    raws: Dict[str, bytes] = {}
    results: Dict[str, Dict[str, Any]] = {}
    for cid in dict.fromkeys(a.claim):
        stmt_path, _ = claim_paths(ctx, cid)
        if not stmt_path.exists():
            results[cid] = {"claim_id": cid, "frozen": False, "problems": [f"write the statement to {stmt_path} first"]}
            continue
        raw = stmt_path.read_bytes()
        entry = m0["claims"].get(cid)
        if entry and entry.get("statement_sha256") == sha(raw) and not a.successor:
            results[cid] = {"claim_id": cid, "frozen": True, "problems": [], "unchanged": True,
                            "statement_sha256": sha(raw), "version": entry.get("version", 1)}
            continue
        if entry and entry.get("statement_sha256") != sha(raw) and not a.successor:
            results[cid] = {"claim_id": cid, "frozen": False, "problems": [
                f"{cid} is already frozen with different bytes. A changed statement is a NEW version: "
                "re-audit it and pass --successor (the old proof and audit are invalidated)."]}
            continue
        problems = static_statement_problems(cid, raw.decode("utf-8"))
        if problems:
            results[cid] = {"claim_id": cid, "frozen": False, "problems": problems}
        else:
            raws[cid] = raw
    t0 = time.time()
    compiled = compile_statements(ctx, {c: r.decode("utf-8") for c, r in raws.items()}, a.timeout) if raws else {}
    elapsed = round(time.time() - t0, 1)
    frozen_entries: Dict[str, Dict[str, Any]] = {}
    for cid, (code, out) in compiled.items():
        problems = []
        if lean_errors(out) or code != 0:
            problems.append("does not elaborate")
        if "sorry" in out:
            problems.append("elaboration reports sorry")
        res: Dict[str, Any] = {"claim_id": cid, "frozen": not problems, "problems": problems,
                               "compiler_feedback": "\n".join(out.splitlines()[:40])}
        if not problems:
            raw = raws[cid]
            masked = code_mask(raw.decode("utf-8"))
            extra_defs = [d for d in re.findall(
                r"^\s*(?:noncomputable\s+)?(?:def|abbrev|structure|inductive|class)\s+(\S+)", masked, re.M) if d != "claim"]
            frozen_entries[cid] = {"sha": sha(raw), "extra_defs": extra_defs}
            res.update(statement_sha256=sha(raw), supporting_definitions=extra_defs)
        results[cid] = res

    def apply(m: Dict[str, Any]) -> None:
        for cid, fe in frozen_entries.items():
            entry = m["claims"].get(cid)
            version = (entry or {}).get("version", 0) + (1 if (entry and a.successor) or not entry else 0)
            m["claims"][cid] = {
                "claim_id": cid, "version": version, "state": "FROZEN_UNPROVED",
                "statement_file": f"Claims/{cid}.lean", "statement_sha256": fe["sha"],
                "export": f"PaperAudit.{cid}.claim", "supporting_definitions": fe["extra_defs"],
                "statement_audit": (entry or {}).get("statement_audit") if not a.successor else None,
            }
            results[cid]["version"] = version

    if frozen_entries:
        ctx.update_manifest(apply)
    ordered = [results[c] for c in dict.fromkeys(a.claim)]
    ok = all(r["frozen"] for r in ordered)
    if len(ordered) == 1:
        print(json.dumps(ordered[0], indent=2, ensure_ascii=False))
    else:
        print(json.dumps({"frozen": [r["claim_id"] for r in ordered if r["frozen"]],
                          "failed": [r["claim_id"] for r in ordered if not r["frozen"]],
                          "compile_elapsed_s": elapsed, "results": ordered}, indent=2, ensure_ascii=False))
    sys.exit(0 if ok else 1)


def cmd_scaffold(a: argparse.Namespace) -> None:
    ctx = Ctx(Path(a.audit_dir))
    cid = a.claim
    stmt_path, proof_path = claim_paths(ctx, cid)
    m = ctx.manifest()
    entry = m["claims"].get(cid) or die(f"{cid} is not frozen")
    raw = stmt_path.read_bytes()
    if sha(raw) != entry["statement_sha256"]:
        die(f"{cid}: statement file changed since freeze")
    if proof_path.exists() and not a.force:
        die(f"{proof_path} exists (use --force to reset it)")
    body = (raw.decode("utf-8").replace("\r\n", "\n").rstrip("\n") + "\n\n" + SEPARATOR.format(cid=cid) + "\n\n"
            f"namespace PaperAudit.{cid}\n\n"
            "-- Helper lemmas may go here. Finish with EXACTLY ONE of:\n"
            "--   theorem proved  : claim   := by ...\n"
            "--   theorem refuted : ¬ claim := by ...\n"
            "-- Optional extras, reported but never a substitute for the two above:\n"
            "--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...\n"
            "--   theorem repaired   : <claim with the missing hypothesis added>          := ...\n\n"
            f"end PaperAudit.{cid}\n")
    write(proof_path, body)
    print(json.dumps({"claim_id": cid, "proof_file": str(proof_path)}))


def cmd_verify(a: argparse.Namespace) -> None:
    ctx = Ctx(Path(a.audit_dir))
    cid = a.claim
    stmt_path, proof_path = claim_paths(ctx, cid)
    m = ctx.manifest()
    entry = m["claims"].get(cid) or die(f"{cid} is not frozen")
    res: Dict[str, Any] = {"claim_id": cid, "lean_status": "FAILED", "problems": [], "axioms": {},
                           "file": f"Proofs/{cid}.lean", "statement_sha256": entry["statement_sha256"]}

    def finish() -> None:
        entry["state"] = {"PASSED": "PROVED", "REFUTED": "REFUTED"}.get(res["lean_status"], "FROZEN_UNPROVED")
        entry["lean"] = {k: res[k] for k in ("lean_status", "axioms", "problems", "extras", "elapsed_s")
                         if k in res}
        entry["lean"]["compiler_feedback"] = res.get("compiler_feedback", "")
        if proof_path.exists():
            entry["proof_sha256"] = sha(proof_path.read_bytes())

        def apply(fresh: Dict[str, Any]) -> None:
            cur = fresh["claims"].get(cid)
            if cur and cur.get("statement_sha256") != entry["statement_sha256"]:
                res["problems"].append("statement was re-frozen while this check ran; result discarded")
                res["lean_status"] = "FAILED"
                return
            fresh["claims"][cid] = {**(cur or {}), **entry}

        ctx.update_manifest(apply)
        print(json.dumps(res, indent=2, ensure_ascii=False))
        sys.exit(0)

    frozen = stmt_path.read_bytes() if stmt_path.exists() else b""
    if sha(frozen) != entry["statement_sha256"]:
        res["problems"].append("STATEMENT DRIFT: Claims file no longer matches the frozen hash")
        finish()
    if not proof_path.exists():
        res["problems"].append("no proof file")
        finish()
    # Editors on Windows rewrite line endings; that is not statement drift.
    text = read(proof_path).replace("\r\n", "\n")
    prefix = frozen.decode("utf-8").replace("\r\n", "\n").rstrip("\n") + "\n\n" + SEPARATOR.format(cid=cid) + "\n"
    if not text.startswith(prefix):
        res["problems"].append("STATEMENT DRIFT: the proof file does not start with the frozen statement bytes "
                               "(restore with `scaffold --force` and re-apply the proof)")
        finish()
    free = code_mask(text[len(prefix):])
    bad = sorted(set(PROOF_FORBIDDEN.findall(free)))
    if bad:
        res["problems"].append(f"forbidden constructs in proof area: {bad}")
        finish()
    ns = f"PaperAudit.{cid}"
    have = {k: bool(re.search(rf"^\s*(?:private\s+)?(?:theorem|lemma)\s+{k}\b", free, re.M))
            for k in ("proved", "refuted", "nonvacuous", "repaired")}
    if have["proved"] and have["refuted"]:
        res["problems"].append("both `proved` and `refuted` are declared; exactly one is allowed")
        finish()
    if not (have["proved"] or have["refuted"]):
        res["problems"].append("neither `theorem proved : claim` nor `theorem refuted : ¬ claim` is declared")
    probe = text.rstrip("\n") + "\n\n-- ==== mechanical probe appended by math_v5_audit.py verify ====\n"
    if have["proved"]:
        probe += f"example : {ns}.claim := {ns}.proved\n"
    if have["refuted"]:
        probe += f"example : ¬ {ns}.claim := {ns}.refuted\n"
    for k, present in have.items():
        if present:
            probe += f"#print axioms {ns}.{k}\n"
    tmp = proof_path.with_name(f"_probe_{cid}.lean")
    write(tmp, probe)
    t0 = time.time()
    try:
        code, out = run_lean(tmp, timeout=a.timeout)
    finally:
        tmp.unlink(missing_ok=True)
    res["elapsed_s"] = round(time.time() - t0, 1)
    out = out.replace(f"_probe_{cid}.lean", f"{cid}.lean")
    res["compiler_feedback"] = "\n".join(out.splitlines()[:80])
    errs = lean_errors(out)
    if code == 124:
        res["problems"].append(out)
    if errs:
        res["problems"].append(f"{len(errs)} compile error(s)")
    for k in have:
        mm = re.search(rf"'{re.escape(ns)}\.{k}' depends on axioms: \[([^\]]*)\]", out, re.S)
        if mm:
            res["axioms"][k] = [x.strip() for x in mm.group(1).replace("\n", " ").split(",") if x.strip()]
        elif re.search(rf"'{re.escape(ns)}\.{k}' does not depend on any axioms", out):
            res["axioms"][k] = []
    main = "proved" if have["proved"] else "refuted" if have["refuted"] else None
    if main and not errs and code == 0:
        ax = res["axioms"].get(main)
        if ax is None:
            res["problems"].append("axiom report missing")
        elif "sorryAx" in ax:
            res["problems"].append("proof depends on sorryAx (a stub is not a proof)")
        elif set(ax) - STANDARD_AXIOMS:
            res["problems"].append(f"non-standard axioms: {sorted(set(ax) - STANDARD_AXIOMS)}")
        else:
            res["lean_status"] = "PASSED" if main == "proved" else "REFUTED"
    res["extras"] = {k: ("sorryAx" not in (res["axioms"].get(k) or ["sorryAx"]) and not errs)
                     for k in ("nonvacuous", "repaired") if have[k]}
    finish()


def cmd_status(a: argparse.Namespace) -> None:
    ctx = Ctx(Path(a.audit_dir))
    m = ctx.manifest()
    rows = {cid: {"state": e["state"], "version": e["version"],
                  "audit": (e.get("statement_audit") or {}).get("verdict")} for cid, e in sorted(m["claims"].items())}
    counts: Dict[str, int] = {}
    for r in rows.values():
        counts[r["state"]] = counts.get(r["state"], 0) + 1
    print(json.dumps({"counts": counts, "claims": rows}, indent=2))


def cmd_record_audit(a: argparse.Namespace) -> None:
    """Attach a statement-audit verdict to the manifest entry it audited (hash-bound)."""
    ctx = Ctx(Path(a.audit_dir))
    audits = load_json(Path(a.file))
    audits = audits.get("audits", audits) if isinstance(audits, dict) else audits
    done, skipped = [], []

    def apply(m: Dict[str, Any]) -> None:
        for au in audits:
            cid = au.get("claim_id")
            e = m["claims"].get(cid)
            if not e:
                skipped.append(f"{cid}: not frozen")
                continue
            if au.get("verdict") not in ("FAITHFUL", "FAITHFUL_WITH_DEVIATIONS", "UNFAITHFUL", "VACUOUS"):
                skipped.append(f"{cid}: bad verdict {au.get('verdict')!r}")
                continue
            au["statement_sha256"] = e["statement_sha256"]
            e["statement_audit"] = au
            done.append(cid)

    ctx.update_manifest(apply)
    print(json.dumps({"recorded": done, "skipped": skipped}))


# --------------------------------------------------------------------------- fork
def cmd_fork(a: argparse.Namespace) -> None:
    """Start a new tagged run from another run's finished stage, so one stage can
    be re-run under a different model on identical inputs (stage ablations)."""
    src = Ctx(Path(a.audit_dir))
    ns = argparse.Namespace(paper=str(src.paper), tag=a.tag)
    import contextlib
    import io
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        cmd_init(ns)
    new = json.loads(buf.getvalue())
    dst = Ctx(Path(new["audit_dir"]))
    if dst.dir == src.dir:
        die("fork needs a different --tag")
    names = ["claims.json", "claims.md", "notation.md", "assumptions.md", "coverage.json"]
    if a.stage == "statements":
        names += [p.name for p in (src.dir / "audit").glob("statement_audit_*.json")]
        names += [p.name for p in (src.dir / "audit").glob("adversary_*.json")]
    copied = []
    for n in names:
        s = src.dir / "audit" / n
        if s.exists():
            shutil.copy2(s, dst.dir / "audit" / n)
            copied.append(n)
    for f in (src.dir / "checks").glob("*"):
        if a.stage == "statements" and f.is_file():
            shutil.copy2(f, dst.dir / "checks" / f.name)
    if a.stage == "statements":
        m = src.manifest()
        for cid, e in m["claims"].items():
            s = src.work / "Claims" / f"{cid}.lean"
            if not s.exists():
                s = src.dir / "lean" / "Claims" / f"{cid}.lean"
            shutil.copy2(s, dst.work / "Claims" / f"{cid}.lean")
            e["state"] = "FROZEN_UNPROVED"
            e.pop("lean", None)
            e.pop("proof_sha256", None)
        dst.save_manifest(m)
    run = load_json(dst.dir / "audit" / "run.json")
    run["forked_from"] = {"audit_dir": str(src.dir), "stage": a.stage}
    dump_json(dst.dir / "audit" / "run.json", run)
    print(json.dumps({"audit_dir": str(dst.dir), "stage": a.stage, "copied": copied,
                      "resume_at": "Step 4 (prove or refute)" if a.stage == "statements" else "Step 3 (statements)"}, indent=2))


# --------------------------------------------------------------------------- replay
def cmd_replay(a: argparse.Namespace) -> None:
    """Recompile, after the session, every proof the manifest records as PASSED or
    REFUTED, from the copies the report archived under <audit_dir>/lean/ (the
    retained evidence), and compare. Changes nothing but audit/replay.json.

    For each claim: the statement file must still hash to the frozen sha256, the
    proof file must start with those bytes and use no forbidden construct, it must
    compile with no error, and the named theorem must depend only on the standard
    axioms. All proofs compile in one Lean process; if that process fails in a
    way no single file can be blamed for, each is compiled on its own."""
    ctx = Ctx(Path(a.audit_dir))
    m = ctx.manifest()
    arch = ctx.dir / "lean"
    targets = {cid: e for cid, e in sorted(m["claims"].items())
               if (e.get("lean") or {}).get("lean_status") in ("PASSED", "REFUTED")}
    claims: Dict[str, Dict[str, Any]] = {}
    texts: Dict[str, str] = {}
    have_by: Dict[str, Dict[str, bool]] = {}
    for cid, e in targets.items():
        rec = {"recorded": e["lean"]["lean_status"], "replayed": None, "problems": [], "axioms": None}
        claims[cid] = rec
        stmt = next((p for p in (arch / "Claims" / f"{cid}.lean", ctx.work / "Claims" / f"{cid}.lean") if p.is_file()), None)
        proof = next((p for p in (arch / "Proofs" / f"{cid}.lean", ctx.work / "Proofs" / f"{cid}.lean") if p.is_file()), None)
        if stmt is None or proof is None:
            rec["problems"].append("retained statement or proof file missing")
            continue
        frozen = stmt.read_bytes()
        if sha(frozen) != e.get("statement_sha256"):
            rec["problems"].append("statement file does not match the frozen sha256")
            continue
        if e.get("proof_sha256") and sha(proof.read_bytes()) != e["proof_sha256"]:
            rec["problems"].append("proof file differs from the one verify recorded")
            continue
        text = read(proof).replace("\r\n", "\n")
        prefix = frozen.decode("utf-8").replace("\r\n", "\n").rstrip("\n") + "\n\n" + SEPARATOR.format(cid=cid) + "\n"
        if not text.startswith(prefix):
            rec["problems"].append("proof file does not start with the frozen statement")
            continue
        free = code_mask(text[len(prefix):])
        bad = sorted(set(PROOF_FORBIDDEN.findall(free)))
        if bad:
            rec["problems"].append(f"forbidden constructs: {bad}")
            continue
        have = {k: bool(re.search(rf"^\s*(?:private\s+)?(?:theorem|lemma)\s+{k}\b", free, re.M)) for k in ("proved", "refuted")}
        main = "proved" if have["proved"] and not have["refuted"] else "refuted" if have["refuted"] and not have["proved"] else None
        if main is None:
            rec["problems"].append("not exactly one of `proved` / `refuted`")
            continue
        ns = f"PaperAudit.{cid}"
        neg = "" if main == "proved" else "¬ "
        texts[cid] = (text.rstrip("\n") + "\n\n-- ==== replay probe ====\n"
                      f"example : {neg}{ns}.claim := {ns}.{main}\n#print axioms {ns}.{main}\n")
        have_by[cid] = have
    scratch = LEAN_PROJECT / LEAN_PROJECT.name / "Audit" / f"_replay_{os.getpid()}"
    scratch.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    lean_available = True
    try:
        raw: List[str] = []
        outs = compile_statements(ctx, texts, a.timeout, scratch=scratch, raw=raw) if texts else {}
        # compile_statements gives every claim the same message when it cannot blame
        # one file (an error outside every claim's lines, a timeout): then compile each alone.
        values = list(outs.values())
        if len(values) > 1 and values[0][0] not in (0, 125, 127) and all(v == values[0] for v in values):
            raw = []
            outs = {c: compile_statements(ctx, {c: t}, a.timeout, scratch=scratch, raw=raw)[c] for c, t in texts.items()}
    finally:
        shutil.rmtree(scratch, ignore_errors=True)
    for cid, (code, out) in outs.items():
        rec = claims[cid]
        if code in (125, 127):
            lean_available = False
            rec["problems"].append(out.strip().splitlines()[0] if out.strip() else "Lean unavailable")
            continue
        main = "proved" if have_by[cid]["proved"] else "refuted"
        # Errors are attributed by position. The axiom line names its declaration,
        # which belongs to this claim alone, so it is looked up in the whole output.
        whole = out + "\n" + "\n".join(raw)
        mm = re.search(rf"'PaperAudit\.{re.escape(cid)}\.{main}' depends on axioms: \[([^\]]*)\]", whole, re.S)
        axioms = [x.strip() for x in mm.group(1).replace("\n", " ").split(",") if x.strip()] if mm else (
            [] if re.search(rf"'PaperAudit\.{re.escape(cid)}\.{main}' does not depend on any axioms", whole) else None)
        rec["axioms"] = axioms
        errs = lean_errors(out)
        if code == 124:
            rec["problems"].append("timeout")
        elif errs:
            rec["problems"].append(f"{len(errs)} compile error(s): {errs[0][:200]}")
        elif axioms is None:
            rec["problems"].append("axiom report missing")
        elif set(axioms) - STANDARD_AXIOMS:
            rec["problems"].append(f"non-standard axioms: {sorted(set(axioms) - STANDARD_AXIOMS)}")
        else:
            rec["replayed"] = "PASSED" if main == "proved" else "REFUTED"
    checked = sum(1 for r in claims.values() if r["replayed"] and r["replayed"] == r["recorded"])
    result = {"required": len(claims), "checked": checked, "complete": checked == len(claims) and lean_available,
              "lean_available": lean_available, "elapsed_s": round(time.time() - t0, 1),
              "lean_project": str(LEAN_PROJECT), "claims": claims,
              "note": "Replay checks the named declarations against the frozen statements. It does not "
                      "establish that a statement is faithful to the paper; the statement audit records that."}
    dump_json(ctx.dir / "audit" / "replay.json", result)
    print(json.dumps({k: v for k, v in result.items() if k != "claims"}, indent=2))


# --------------------------------------------------------------------------- report
def cmd_report(a: argparse.Namespace) -> None:
    ctx = Ctx(Path(a.audit_dir))
    claims = ctx.claims()
    m = ctx.manifest()
    vdata = load_json(ctx.dir / "audit" / "verdicts.json")
    verdicts = {v["claim_id"]: v for v in (vdata.get("verdicts", []) if isinstance(vdata, dict) else vdata)}
    paper_text = read(ctx.paper)
    problems: List[str] = []
    results, findings = [], []
    tot = {k: 0 for k in ("snippets_extracted", "routed_to_math", "routed_to_lean", "lean_passed", "lean_refuted",
                          "lean_failed", "fallbacks_run", "errors_detected", "claims_proved", "claims_refuted",
                          "assumption_gaps", "not_formalizable", "unsettled", "reviewed_informally",
                          "statements_frozen", "statement_audits_failed")}

    # archive Lean files next to the paper (the shared Lean project is gitignored)
    archive = ctx.dir / "lean"
    if ctx.work.exists():
        for sub in ("Claims", "Proofs"):
            dst = archive / sub
            dst.mkdir(parents=True, exist_ok=True)
            for f in (ctx.work / sub).glob("C*.lean"):
                shutil.copy2(f, dst / f.name)

    for c in claims:
        cid = c["claim_id"]
        v = verdicts.get(cid)
        e = m["claims"].get(cid)
        tot["snippets_extracted"] += 1
        if v is None:
            problems.append(f"{cid}: no verdict in verdicts.json (reported as UNSETTLED)")
            v = {"claim_id": cid, "audit_status": "UNSETTLED", "confidence": 0.0,
                 "reasoning": "No verdict was recorded for this claim."}
        st = v.get("audit_status")
        if st not in AUDIT_STATUSES:
            problems.append(f"{cid}: audit_status {st!r} invalid")
            st = "UNSETTLED"
        lean_status = (e or {}).get("lean", {}).get("lean_status") if e else None
        audit_verdict = ((e or {}).get("statement_audit") or {}).get("verdict")
        # Mechanical guards: a Lean-backed status needs the compiler AND the statement audit.
        if st == "PROVED" and not (lean_status == "PASSED" and audit_verdict in ("FAITHFUL", "FAITHFUL_WITH_DEVIATIONS")):
            problems.append(f"{cid}: PROVED needs lean PASSED + a faithful statement audit "
                            f"(lean={lean_status}, audit={audit_verdict}); downgraded to UNSETTLED")
            st = "UNSETTLED"
        if st == "REFUTED" and v.get("refutation_basis", "lean") == "lean" and not (
                lean_status == "REFUTED" and audit_verdict in ("FAITHFUL", "FAITHFUL_WITH_DEVIATIONS")):
            problems.append(f"{cid}: Lean REFUTED needs lean REFUTED + a faithful statement audit "
                            f"(lean={lean_status}, audit={audit_verdict}); downgraded to UNSETTLED")
            st = "UNSETTLED"
        if st == "ASSUMPTION_GAP":
            err = bool(v.get("error_detected"))
        elif st in ("REVIEWED_ERROR", "REFUTED"):
            err = True
        else:
            err = False
        status = "ERROR_DETECTED" if err else V1_STATUS.get(st, "UNVERIFIABLE")
        if st == "ASSUMPTION_GAP" and not err:
            status = "UNVERIFIABLE"
        conf = float(v.get("confidence") or 0.0)
        routed_lean = e is not None
        tot["routed_to_lean" if routed_lean else "routed_to_math"] += 1
        if e:
            tot["statements_frozen"] += 1
            tot["lean_passed"] += lean_status == "PASSED"
            tot["lean_refuted"] += lean_status == "REFUTED"
            tot["lean_failed"] += lean_status not in ("PASSED", "REFUTED")
            tot["statement_audits_failed"] += audit_verdict in ("UNFAITHFUL", "VACUOUS")
        informal = v.get("informal_review")
        tot["fallbacks_run"] += bool(routed_lean and informal)
        tot["reviewed_informally"] += bool(informal)
        tot["errors_detected"] += err
        for key, name in (("PROVED", "claims_proved"), ("REFUTED", "claims_refuted"), ("ASSUMPTION_GAP", "assumption_gaps"),
                          ("NOT_FORMALIZABLE", "not_formalizable"), ("UNSETTLED", "unsettled")):
            tot[name] += st == key

        lean_result = None
        if e:
            _, proof_path = claim_paths(ctx, cid)
            src = proof_path if proof_path.exists() else claim_paths(ctx, cid)[0]
            lean = e.get("lean", {})
            lean_result = {
                "snippet_id": c["snippet_id"], "verifier_name": "math-lean-v5",
                "status": {"PASSED": "NO_ERROR", "REFUTED": "ERROR_DETECTED"}.get(lean_status or "", "UNVERIFIABLE"),
                "lean": {
                    "lean_status": lean_status or "FAILED",
                    "project": "MATH_VERIFICATION/Paper", "file": f"{ctx.dir.name}/lean/{'Proofs' if proof_path.exists() else 'Claims'}/{cid}.lean",
                    "formal_statement": read(claim_paths(ctx, cid)[0]) if claim_paths(ctx, cid)[0].exists() else "",
                    "compiler_feedback": lean.get("compiler_feedback", ""),
                    "axioms": (lean.get("axioms") or {}).get("proved") or (lean.get("axioms") or {}).get("refuted") or [],
                    "project_kept": True, "frozen_statement_sha256": e["statement_sha256"],
                    "statement_version": e["version"], "extras": lean.get("extras", {}),
                    "faithfulness": e.get("statement_audit"),
                },
            }
            _ = src
        entry = {
            "snippet_id": c["snippet_id"], "snippet_type": c["type"], "location": c.get("location", ""),
            "content": c.get("content", ""),
            "route": "verify-math-lean" if routed_lean else "verify-math",
            "route_rationale": c.get("formalizability_note") or c.get("proof_strategy") or "",
            "lean_result": lean_result, "fallback_result": informal,
            "status": status, "error_detected": err, "confidence": conf,
            "audit": {
                "claim_id": cid, "label": c.get("label"), "audit_status": st,
                "formalizable": c.get("formalizable"), "verification_target": c.get("verification_target"),
                "statement_lines": c.get("statement_lines"), "proof_lines": c.get("proof_lines"),
                "depends_on": c.get("depends_on", []), "assumptions": c.get("assumptions", []),
                "deviations": v.get("deviations", []), "missing_hypothesis": v.get("missing_hypothesis"),
                "channels": v.get("channels", []), "reasoning": v.get("reasoning", ""),
                "checks": v.get("checks", []),
            },
        }
        results.append(entry)
        if err and conf >= a.min_confidence:
            q = v.get("exact_quote") or c.get("key_quote") or ""
            if not q or q not in paper_text:
                problems.append(f"{cid}: exact_quote missing or not a substring of the paper; "
                                "fell back to the first line of the statement")
                q = next((ln for ln in c.get("content", "").split("\n") if ln.strip()), "")
            findings.append({
                "snippet_id": c["snippet_id"], "category": v.get("category") or
                ("Formally refuted" if st == "REFUTED" else "Missing hypothesis" if st == "ASSUMPTION_GAP" else "Calculus/Proof error"),
                "severity": v.get("severity") or "critical", "confidence": conf,
                "evidence": v.get("evidence") or v.get("reasoning", ""),
                "verifier": {"REFUTED": "verify-math-lean", "ASSUMPTION_GAP": "math-v5-assumption-gap"}.get(st, "math-v5-adversary"),
                "exact_quote": q, "claim_id": cid, "audit_status": st,
            })
    findings.sort(key=lambda f: -f["confidence"])

    paper_level = vdata if isinstance(vdata, dict) else {}
    crit = [f for f in findings if f["severity"] == "critical"]
    settled = sum(1 for r in results if r["status"] != "UNVERIFIABLE")
    verdict = paper_level.get("verdict") or (
        "CRITICAL_ERRORS" if crit else "MINOR_ERRORS" if findings else
        "INCONCLUSIVE" if settled * 2 < max(1, len(results)) else "NO_ERRORS")
    if crit and verdict != "CRITICAL_ERRORS":
        verdict = "CRITICAL_ERRORS"
    if not findings and verdict in ("CRITICAL_ERRORS", "MINOR_ERRORS"):
        verdict = "INCONCLUSIVE" if settled * 2 < max(1, len(results)) else "NO_ERRORS"
    tot = {k: int(v) for k, v in tot.items()}
    report = {
        "paper_name": ctx.run["paper_name"], "paper_path": ctx.run["paper_path"],
        "pipeline": "orchestrate-math-v5", "tag": ctx.run.get("tag") or None,
        "lean_project": "MATH_VERIFICATION/Paper", "lean_project_kept": True,
        "audit_dir": ctx.dir.name, "totals": tot, "results": results, "findings": findings,
        "verdict": verdict, "verdict_confidence": float(paper_level.get("verdict_confidence") or 0.0),
        "summary": paper_level.get("summary") or "",
        "audit_summary": (f"{tot['snippets_extracted']} claims identified · {tot['claims_proved']} proved in Lean · "
                          f"{tot['claims_refuted']} refuted · {tot['assumption_gaps']} assumption gaps · "
                          f"{tot['not_formalizable']} not formalizable · {tot['unsettled']} unsettled · "
                          f"{tot['reviewed_informally']} reviewed informally"),
        "report_problems": problems,
    }
    if not report["tag"]:
        report.pop("tag")
    dump_json(Path(ctx.run["report_path"]), report)

    # human-readable companions (plan: findings.md + verification_report.md)
    md = [f"# Mathematical audit — {ctx.run['paper_name']}", "", "```", "Mathematical audit:"]
    md += [f"- {tot['snippets_extracted']} claims identified", f"- {tot['claims_proved']} proved in Lean",
           f"- {tot['claims_refuted']} refuted", f"- {tot['assumption_gaps']} assumption gaps",
           f"- {tot['not_formalizable']} not formalizable without additional definitions",
           f"- {tot['unsettled']} unsettled (Lean could not settle; informal review recorded)",
           f"- {tot['lean_failed']} frozen statements without a compiling proof or refutation", "```", "",
           f"**Verdict:** {verdict} (confidence {report['verdict_confidence']:.2f})", "", report["summary"], ""]
    for r in results:
        au = r["audit"]
        md += [f"## Claim {au['claim_id']} — {au.get('label') or r['snippet_id']}", "",
               f"- Status: **{au['audit_status']}** → `{r['status']}` (confidence {r['confidence']:.2f})",
               f"- Location: {r['location']} (lines {au.get('statement_lines')})"]
        if r["lean_result"]:
            ln = r["lean_result"]["lean"]
            f_ = ln.get("faithfulness") or {}
            md += [f"- Lean: `{ln['file']}` — {ln['lean_status']}; statement audit: {f_.get('verdict', 'not audited')}"]
        if au.get("deviations"):
            md += ["- Deviations from the paper: " + "; ".join(str(d) for d in au["deviations"])]
        if au.get("missing_hypothesis"):
            md += [f"- Missing hypothesis: {au['missing_hypothesis']}"]
        if au.get("reasoning"):
            md += [f"- Notes: {au['reasoning']}"]
        md.append("")
    write(ctx.dir / "reports" / "verification_report.md", "\n".join(md))
    fm = [f"# Findings — {ctx.run['paper_name']}", ""]
    if not findings:
        fm.append("No finding at or above the promotion threshold.")
    for n, f in enumerate(findings, 1):
        fm += [f"## {n}. {f['category']} — {f['claim_id']} ({f['severity']}, confidence {f['confidence']:.2f})", "",
               "> " + f["exact_quote"].replace("\n", "\n> "), "", f["evidence"], ""]
    write(ctx.dir / "audit" / "findings.md", "\n".join(fm))
    print(json.dumps({"report": ctx.run["report_path"], "results": len(results), "findings": len(findings),
                      "verdict": verdict, "audit_summary": report["audit_summary"], "problems": problems},
                     indent=2, ensure_ascii=False))


# --------------------------------------------------------------------------- main
def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("init"); s.add_argument("--paper", required=True); s.add_argument("--tag", default="")
    s.set_defaults(fn=cmd_init)
    s = sub.add_parser("claims-check"); s.add_argument("--audit-dir", required=True); s.set_defaults(fn=cmd_claims_check)
    s = sub.add_parser("freeze"); s.add_argument("--audit-dir", required=True)
    s.add_argument("--claim", required=True, nargs="+", help="one or more claim ids; several are elaborated in one Lean process")
    s.add_argument("--successor", action="store_true", help="re-freeze a changed statement as a new version")
    s.add_argument("--timeout", type=int, default=1200)
    s.set_defaults(fn=cmd_freeze)
    s = sub.add_parser("scaffold"); s.add_argument("--audit-dir", required=True); s.add_argument("--claim", required=True)
    s.add_argument("--force", action="store_true"); s.set_defaults(fn=cmd_scaffold)
    s = sub.add_parser("verify"); s.add_argument("--audit-dir", required=True); s.add_argument("--claim", required=True)
    s.add_argument("--timeout", type=int, default=900); s.set_defaults(fn=cmd_verify)
    s = sub.add_parser("status"); s.add_argument("--audit-dir", required=True); s.set_defaults(fn=cmd_status)
    s = sub.add_parser("record-audit"); s.add_argument("--audit-dir", required=True); s.add_argument("--file", required=True)
    s.set_defaults(fn=cmd_record_audit)
    s = sub.add_parser("fork", help="new tagged run reusing another run's inventory or frozen statements")
    s.add_argument("--audit-dir", required=True); s.add_argument("--tag", required=True)
    s.add_argument("--stage", choices=("inventory", "statements"), default="statements"); s.set_defaults(fn=cmd_fork)
    s = sub.add_parser("replay", help="recompile the archived proofs of every PASSED/REFUTED claim; writes audit/replay.json")
    s.add_argument("--audit-dir", required=True); s.add_argument("--timeout", type=int, default=3600)
    s.set_defaults(fn=cmd_replay)
    s = sub.add_parser("report"); s.add_argument("--audit-dir", required=True)
    s.add_argument("--min-confidence", type=float, default=0.7, help="findings[] promotion threshold (v1: 0.7)")
    s.set_defaults(fn=cmd_report)
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
