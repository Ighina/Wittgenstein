"""Orchestrator adjudication for paper 0006 (orchestrate-math-v5-bal): writes audit/verdicts.json."""
import json
import sys

A = sys.argv[1]
adv = {}
for f in ("adversary_A.json", "adversary_B.json"):
    for r in json.load(open(f"{A}/audit/{f}", encoding="utf-8"))["reviews"]:
        adv[r["claim_id"]] = r
aud = {r["claim_id"]: r for r in
       json.load(open(f"{A}/audit/statement_audit_S1.json", encoding="utf-8"))["audits"]}


def devs(c):
    d = aud.get(c, {}).get("deviations") or []
    return [x if isinstance(x, str) else json.dumps(x, ensure_ascii=False) for x in d]


def v(cid, status, err, conf, sev, cat, quote, evidence, reasoning, channels,
      basis=None, missing=None, checks=()):
    return {"claim_id": cid, "audit_status": status, "error_detected": err, "confidence": conf,
            "severity": sev, "category": cat, "exact_quote": quote, "evidence": evidence,
            "reasoning": reasoning, "channels": channels, "refutation_basis": basis,
            "missing_hypothesis": missing, "deviations": devs(cid), "checks": list(checks),
            "informal_review": adv.get(cid, {})}


def q(c):
    return adv[c].get("exact_quote")


def ev(c):
    return adv[c].get("evidence")


V = [
    v("C01", "PROVED", False, 0.96, None, None, None,
      "Lean proved $\\|e^{i\\alpha}-e^{i(\\alpha+\\Delta)}\\| = \\sqrt{(1-\\cos\\Delta)^2+\\sin^2\\Delta}"
      " \\le |\\Delta|$ for all real $\\alpha,\\Delta$.",
      "Lean PASSED on a statement audited FAITHFUL_WITH_DEVIATIONS (operator norm of diag(0,z) "
      "rendered as |z|); adversary agrees.",
      ["lean", "adversary", "python"], checks=["checks/C01_C02_C13_numeric.py"]),
    v("C02", "REVIEWED_OK", False, 0.85, None, None, None, ev("C02"),
      "Python recomputation by the adversary: log_phi 2 = 1.44042009...",
      ["adversary", "python"], checks=["checks/C01_C02_C13_numeric.py"]),
    v("C03", "PROVED", False, 0.97, None, None, None,
      "Lean proved: for any 0/1 integer matrix, rows linearly independent over ZMod 2 imply rows "
      "linearly independent over R.",
      "Lean PASSED on a statement audited faithful (stronger than needed: every 0/1 matrix).",
      ["lean", "adversary"], checks=["checks/C03_C04_C07_rank.py"]),
    v("C04", "PROVED", False, 0.97, None, None, None,
      "Lean proved solvability of $Hv=w$ for a full-row-rank real $(n-k)\\times n$ matrix $H$, and "
      "non-uniqueness when $k>0$.",
      "Lean PASSED on a statement audited faithful (k <= n made explicit). Uses C03 (proved).",
      ["lean", "adversary"], checks=["checks/C03_C04_C07_rank.py"]),
    v("C05", "REFUTED", True, 0.9, "critical", "incorrect_derivation", q("C05"), ev("C05"),
      "Eq. (4) treats the XOR of codeword bits as real addition. Python (adversary): on the Steane "
      "code, v = (-1,1,0,0,0,0,1) solves Hv = e_1 (the paper's own Eq. (6)), yet the transversal "
      "gate puts phase exponents 0 and 2 on different kets of |0>_L; no real v makes the "
      "transversal product a logical phase gate for all alpha (augmented system rank 8 vs 7). "
      "The Steane instance C06 is refuted in Lean on an audited statement. A transversal logical "
      "P(alpha) for all alpha on a code with transversal Cliffords would also contradict "
      "Eastin-Knill. The general claim has no Lean statement (PARTIALLY formalisable), so the "
      "basis is Python plus the Lean-refuted instance.",
      ["adversary", "python", "lean"], basis="python",
      checks=["checks/C05_C06_steane.py", "checks/C08_eq4_steane.py"]),
    v("C06", "REFUTED", True, 0.96, "critical", "incorrect_equation", q("C06"),
      "Lean proved $\\neg$claim. At $\\alpha=\\pi/2$ the ket $(\\ell,a,b,c)=(0,1,0,1)$ acquires "
      "$e^{2i\\alpha}=-1$ while $(0,0,0,0)$ acquires $1$, so "
      "$P(-\\alpha)\\otimes P(\\alpha)\\otimes 1^{\\otimes 4}\\otimes P(\\alpha)$ is not a logical "
      "phase gate, even up to a global phase.",
      "Lean REFUTED on a statement audited FAITHFUL_WITH_DEVIATIONS. The global-phase weakening "
      "makes the claim easier to satisfy, so refuting it is stronger. The refuting instance "
      "alpha = pi/2 (logical S) is in the paper's intended domain. The adversary's Python agrees "
      "(fidelity with logical T is 0.75 at alpha = pi/4).",
      ["lean", "adversary", "python"], basis="lean", checks=["checks/C05_C06_steane.py"]),
    v("C07", "REVIEWED_OK", False, 0.8, None, None, None, ev("C07"),
      "Adversary: Gaussian elimination is O(n^3), and the k completion rows exist over F_2 by a "
      "dimension count. The paper leaves this unargued, but it is not a defect.",
      ["adversary", "python"], checks=["checks/C03_C04_C07_rank.py"]),
    v("C08", "REVIEWED_ERROR", True, 0.8, "critical", "proof_gap", q("C08"), ev("C08"),
      "The recursion's fault tolerance rests on the transversal P(alpha)_L of Eq. (4), which is "
      "false (C05, refuted; C06, refuted in Lean). Verifying the magic state needs "
      "P(alpha)_L X_L P(-alpha)_L, i.e. a fault-tolerant controlled P(2 alpha)_L, which the paper "
      "does not have. The cost 'O(n)' also ignores the recursion depth m. The adversary suggested "
      "a separate claim for the magic-state verification step (l. 17); it is reported here "
      "instead.",
      ["adversary", "python"], basis="informal", checks=["checks/C08_eq4_steane.py"]),
    v("C09", "REVIEWED_ERROR", True, 0.85, "critical", "incorrect_bound", q("C09"), ev("C09"),
      "The stated count O(eps log[1/eps] ...) tends to 0 as eps -> 0, which contradicts the "
      "paper's own Omega(log 1/eps) lower bound (C12) and its Abstract. The angle tolerance "
      "'eps log_2(1/eps) ...' is larger than eps (0.58 vs 0.1 at eps = 0.1). The claim is not "
      "formalisable (asymptotics with an undefined iterated-log product), so the adversary "
      "settled it with Python numerics.",
      ["adversary", "python"], basis="python", checks=["checks/C09_gatecount.py"]),
    v("C10", "REVIEWED_ERROR", True, 0.85, "critical", "incorrect_equation", q("C10"), ev("C10"),
      "A Lean statement was frozen, but the statement auditor rejected it as UNFAITHFUL with "
      "underspecified_source=true: the iterated-log product and its termination are undefined, "
      "and the required accuracy (delta vs eps) is ambiguous. No Lean evidence is used. Python "
      "(adversary): under every reading where the product is >= 1, m = ceil(eps/[...]) = 1 for "
      "eps <= 1/2, so the gate set is {H, S} with worst-case angle gap 4.71 >> eps. m should be "
      "about log_2(1/delta).",
      ["adversary", "python"], basis="python", checks=["checks/C10_m_value.py"]),
    v("C11", "REVIEWED_ERROR", True, 0.75, "critical", "unsupported_claim", q("C11"), ev("C11"),
      "The main gate count O(log . loglog . ...) is never derived. The only derivation (C09) gives "
      "O(eps log ...), m evaluates to 1 (C10), and fault tolerance rests on the false Eq. (4) "
      "(C05 refuted, C06 refuted in Lean). The statement is not refuted, but the paper's argument "
      "does not establish it. Rests on C08, C09 and C10.",
      ["adversary"], basis="informal"),
    v("C12", "REVIEWED_OK", False, 0.85, None, None, None, ev("C12"),
      "Cited volume-counting bound; the adversary confirms the standard reading.", ["adversary"]),
    v("C13", "REVIEWED_OK", False, 0.85, None, None, None, ev("C13"),
      "Cited Z-X-Z Euler decomposition, checked numerically on 2000 random unitaries with "
      "closed-form angles (max error 1.6e-15).",
      ["adversary", "python"], checks=["checks/C13_euler.py"]),
    v("C14", "REVIEWED_OK", False, 0.6, None, None, None, ev("C14"),
      "The teleportation gadget algebra was checked symbolically: the outcomes give P(+-alpha) "
      "and the P(2 alpha) correction is right. Figures 1-2 are images and could not be traced. "
      "The magic-state verification gap is reported under C08.",
      ["adversary", "python"], checks=["checks/C14_teleport.py"]),
]

out = {
    "verdicts": V,
    "verdict": "CRITICAL_ERRORS",
    "verdict_confidence": 0.92,
    "summary": (
        "14 claims. Lean settled 4 claims on independently audited statements: C01 (phase-gate "
        "perturbation bound), C03 (F_2 full rank implies R full rank) and C04 (Hv = w solvable, "
        "non-unique for k > 0) PROVED; C06 (Eq. (6), Steane transversal P(alpha)_L) REFUTED at "
        "alpha = pi/2. A fifth statement (C10) was rejected by the auditor as underspecified in "
        "the source and settled informally. The core method fails: Eqs. (4) and (6) treat bitwise "
        "XOR as real addition, so the transversal 'logical phase gate' is not logical (consistent "
        "with Eastin-Knill). The recursion (C08) and the main gate-count claim (C11) therefore "
        "lose their fault-tolerance basis. The quantitative formulas in the Conclusions are also "
        "wrong: the gate count O(eps log ...) (C09) and m = ceil(eps/...) = 1 (C10). Lean and the "
        "adversary agree on every claim both examined."
    ),
}
json.dump(out, open(f"{A}/audit/verdicts.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("ok", len(V))
