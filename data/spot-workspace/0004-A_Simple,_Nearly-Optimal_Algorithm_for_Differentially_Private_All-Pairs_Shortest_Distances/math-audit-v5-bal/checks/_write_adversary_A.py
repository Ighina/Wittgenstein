import json, os
here = os.path.dirname(os.path.abspath(__file__))
audit = os.path.dirname(here)
paper = open(os.path.join(audit, '..', 'paper.md'), encoding='utf-8').read()


def nd(cid, conf, restate, attack, steps, ledger, cross, hint, note, evidence, checks=None, readings=None):
    return {"claim_id": cid, "outcome": "NO_DEFECT_FOUND", "error_detected": False, "confidence": conf,
            "severity": None, "category": None, "defect_location": None, "exact_quote": None,
            "evidence": evidence, "missing_hypothesis": None, "stated_elsewhere": None,
            "counterexample": None, "checks": checks or [],
            "passes": {"restate": restate, "attack": attack, "proof_steps": steps,
                       "hypothesis_ledger": ledger, "cross_statement": cross},
            "alternate_readings": readings or [], "prover_hint": hint, "prover_note": note,
            "new_claim_suggested": None}


R = []
R.append(nd("C01", 0.93,
 "For eps,delta in [0,1], k>=1: k mechanisms each (eps/k,delta/k)-DP (adaptive) compose to (eps,delta)-DP.",
 "k=1 trivial; standard basic composition gives (sum eps_i, sum delta_i)-DP, here exactly (eps,delta). Range [0,1] unnecessary but harmless. k=0 (if 0 in N) is a degenerate empty algorithm, trivially DP.",
 "No proof (cited DMNS06/DL09). Statement matches the cited result.",
 "eps,delta range not needed; no hidden hypothesis.",
 "Used for s x eps/(2s) + eps/2 (Thm 3.1) and log n levels of eps/log n (Lemma 3.2): both match the form.",
 "unclear", "Standard basic composition; needs a DP framework (cite).",
 "Basic composition (Dwork-Roth Thm 3.16) gives $(\\sum\\varepsilon_i,\\sum\\delta_i)$; with $\\varepsilon_i=\\varepsilon/k,\\delta_i=\\delta/k$ this is $(\\varepsilon,\\delta)$."))
R.append(nd("C02", 0.9,
 "For eps,delta in (0,1], k>=1: k mechanisms each (eps',delta/(2k))-DP with eps'=eps/(2 sqrt(2k log(2/delta))) compose to (eps,delta)-DP; remark l.89: pure eps'-DP mechanisms likewise.",
 "From DR14 Thm 3.20 with delta''=delta/2, delta'=delta/(2k): total delta = k*delta/(2k)+delta/2 = delta; total eps = sqrt(2k ln(2/delta)) eps' + k eps'(e^{eps'}-1) = eps/2 + k eps'(e^{eps'}-1). Scan over eps in (0,1], delta in [1e-12,1], k up to 1e8, log natural or base 2: max total/eps = 0.725 <= 1.",
 "No proof; parameter instantiation checked numerically (OK). Remark: eps'-DP implies (eps',delta/2k)-DP (OK).",
 "delta>0 needed for ln(2/delta) finite and DR14's delta''>0: stated. eps<=1 bounds the second-order term: stated.",
 "Applications at l.428/445/453 print eps/(4 sqrt2 s log(2/delta)) without the square root over s log(2/delta) -- a possible defect of those steps (C25, Thm 4.2/4.4 proofs), not of Lemma 2.2.",
 "unclear", "Cite DR14 Thm 3.20; the numerical instantiation check suffices.",
 "`checks/C02_advcomp.py`: `max total_eps/eps = 0.7246761168954928 (<=1 required); delta total = delta`.",
 ["checks/C02_advcomp.py"]))
R.append(nd("C03", 0.95,
 "For f: X -> R^k with l1 sensitivity Delta_1(f), M(X)=f(X)+(Y_1..Y_k), Y_i iid Lap(Delta_1(f)/eps), is eps-DP.",
 "Standard Laplace mechanism (DMNS06; DR14 Thm 3.6). Degenerate Delta_1=0: point mass, f constant on neighbours, fine.",
 "Cited, no proof; matches the source.", "eps>0 implicit (division).",
 "Consistent with Def 2.2 sensitivity used in C10.",
 "unclear", "Standard; cite DR14 Thm 3.6.", "Statement is the textbook Laplace mechanism."))
R.append(nd("C04", 0.85,
 "There is an absolute C such that for all t>=1, b>0, gamma in (0,1): P(|sum_{i<=t} X_i| < C b sqrt(t) log(1/gamma)) >= 1-gamma, X_i iid Lap(b).",
 "Sharp form (CSS11 Lemma 2.8 / Bernstein) is O(b(sqrt(t log(1/gamma)) + log(1/gamma))) <= 2 b sqrt(t) log(1/gamma) when log(1/gamma)>=1. Near gamma=1 the stated bound shrinks to 0, so I checked the (1-gamma)-quantile of |X| / (sqrt(t) ln(1/gamma)) by Monte Carlo: bounded by ~1.77 (about sqrt(pi), density of the sum at 0) uniformly over t and gamma in [1e-4,0.99]; t=1 is exact (ratio 1).",
 "Cited; the paper's form is implied by CSS11 Lemma 2.8 plus a density-at-0 argument for gamma near 1, with an absolute constant.",
 "t=0 would make the strict inequality |0|<0 false -- degenerate, uncharitable reading only.",
 "Applied at l.124 (t Laplace terms, gamma/n^2) and l.416 (2 log n terms): consistent with the form.",
 "unclear", "True with an absolute constant; cite CSS11 Lemma 2.8.",
 "`checks/C04_laplace_sum.py` ratios quantile/(sqrt t ln(1/gamma)) for gamma=0.99..1e-4: t=1 [1.009..1.047]; t=100 [1.769, 1.697, 1.372, 1.007, 0.791, 0.68, 0.617] -- bounded.",
 ["checks/C04_laplace_sum.py"],
 ["Strict '<' with t=0 fails trivially; natural reading t>=1 holds."]))
R.append(nd("C05", 0.88,
 "For X ~ Bin(n,p), p>0, lambda>=0: P[X <= E X - lambda] <= exp(-lambda^2/(2 E X)).",
 "Standard Chernoff lower tail (Chung-Lu). Fails for lambda<0 (lambda=-mu: P[X<=2mu] ~ 1 > e^{-mu/2}) and is undefined for E X=0, but lambda>0 is the conventional implicit reading and the only use (l.294) takes lambda=E[X_i]/2>0.",
 "Cited, no proof.", "Implicit: lambda>0, p>0. Unstated but conventional; the paper's only application satisfies both.",
 "l.294 applies it with lambda=E[X_i]/2 giving e^{-E/8}: arithmetic correct. Whether X_i there is genuinely binomial is a question for that step.",
 "prove", "Formaliser: add lambda>=0 and E X>0; standard multiplicative Chernoff.",
 "Lower-tail Chernoff $P[X\\le\\mu-\\lambda]\\le e^{-\\lambda^2/(2\\mu)}$ is the textbook form.",
 readings=["lambda unrestricted: false for lambda<0 (uncharitable); lambda>=0: true."]))
q = "Proposition E.1. For any $x \\in (0, 1)$, $n > 0$ and $m \\in \\mathbb{Z}^+$, we have that,"
assert q in paper
R.append({"claim_id": "C06", "outcome": "COUNTEREXAMPLE", "error_detected": True, "confidence": 0.93,
 "severity": "minor", "category": "Counterexample",
 "defect_location": "Proposition E.1 statement (l.461) and the proof's reduction (l.466)", "exact_quote": q,
 "evidence": "The proof rewrites $(1-x)^{mx^{-1}\\log n}=n^{a}$ with $a=mx^{-1}\\log(1-x)$ and shows $a\\le -m$ (in fact $a<-m$). But $a<-m \\Rightarrow n^a\\le n^{-m}$ only when $n\\ge 1$; for $0<n<1$, $c\\mapsto n^c$ is decreasing and the inequality reverses strictly. Witness $x=1/2,\\ n=1/2,\\ m=1$ (natural log): LHS $=(1/2)^{2\\ln(1/2)}=2.614>2=n^{-1}$. `checks/C06_counterexample.py`:\n```\ne 0.5 0.5 1 lhs= 2.614063815 rhs= 2.0 FAILS\ne 0.1 0.01 2 lhs= 16384.02592 rhs= 10000.0 FAILS\n2 0.5 0.5 1 lhs= 4.0 rhs= 2.0 FAILS\ne 0.5 2.0 1 lhs= 0.3825461315 rhs= 0.5 holds\n```\nFails in both log bases. With $n\\ge1$ the claim is true (n=1 gives 1<=1). All uses (l.150 with n = number of vertices, l.278/288) have $n\\ge 2$, so downstream results are unaffected.",
 "missing_hypothesis": "n >= 1 (instead of n > 0)", "stated_elsewhere": None,
 "counterexample": "x=1/2, n=1/2, m=1: (1/2)^{2 ln(1/2)} = 2.614 > 2 = n^{-1}",
 "checks": ["checks/C06_counterexample.py"],
 "passes": {"restate": "For all real x in (0,1), real n>0, integer m>=1: (1-x)^{m log(n)/x} <= n^{-m}.",
  "attack": "Boundary n<1 makes log n<0; verified failure numerically for several (x,n,m), both ln and log2.",
  "proof_steps": "rewrite as n^{m x^{-1} log(1-x)}: OK (any base). 'suffices to show a<=-m': WRONG for n<1 (needs n>=1). lim f=-m and f'<0: OK for natural log (base 2: limit -m/ln2, still <= -m).",
  "hypothesis_ledger": "n>0 is used only so log n is defined; the proof silently needs n>=1 for monotonicity of c -> n^c.",
  "cross_statement": "Applications at l.150, l.278, l.288 use n = number of vertices >= 2: harmless there."},
 "alternate_readings": ["log natural or base 2: fails in both for n<1."],
 "prover_hint": "refute",
 "prover_note": "Refute with x=1/2, n=1/2, m=1; the corrected statement with n>=1 is provable via log(1-x) <= -x.",
 "new_claim_suggested": None})
R.append(nd("C07", 0.95,
 "For lambda>0, alpha>=2, gamma in (0,1/2]: log(alpha^{1+lambda}/gamma) <= (1+lambda) log(alpha/gamma).",
 "Scanned lambda in {1e-3..10}, alpha in [2,1e12], gamma in [1e-15,0.5]: max ratio/(1+lambda) = 0.99998 <= 1.",
 "log(alpha^{1+l}/g) = (1+l) log(alpha/g^{1/(1+l)}): OK; g^{1/(1+l)} >= g since g<1: OK; hence <= (1+l) log(alpha/g): OK.",
 "gamma<1 used; alpha>=2 only needed for log(alpha/gamma)>0.",
 "Used with lambda=1 (n^2) in C12: constant 2. Constant depends on lambda, acceptable as lambda is fixed in each use.",
 "prove", "Explicit constant 1+lambda; rpow/log monotonicity.",
 "`checks/C07_C08_logs.py`: `E.2(1) max ratio/(1+lam) = 0.9999755525133666 (<=1)`.", ["checks/C07_C08_logs.py"]))
R.append(nd("C08", 0.95,
 "Exists C such that for all alpha>=2, gamma in (0,1/2]: log(alpha/gamma) <= C log(alpha) log(1/gamma).",
 "Both logs >= log 2 > 0, so a+b <= 2 max(a,b) <= 2 max*min/log2 = (2/log 2) ab. Scan: max ratio = 2.885 = 2/ln 2 at alpha=2, gamma=1/2 (natural log); base 2 gives <= 2.",
 "sum = O(max): OK; O(max)=O(product) since min>=log 2>0: OK (constant 1/log 2 absorbed). 'b = {2,e}' notation sloppy but harmless.",
 "alpha>=2 and gamma<=1/2 both used (lower-bound the min). lambda unused (belongs to part 1).",
 "Used in C21/C22/C26/C29; holds with constant 2/ln 2.",
 "prove", "C = 2/log 2 (or 3 for natural log): a+b <= 2ab/log 2 when a,b >= log 2.",
 "`checks/C07_C08_logs.py`: `E.2(2) max ratio = 2.8853900817779268  bound 2/ln2= 2.8853900817779268`.",
 ["checks/C07_C08_logs.py"]))
with open(os.path.join(audit, 'audit', 'adversary_A.json'), 'w', encoding='utf-8') as f:
    json.dump({"reviews": R}, f, indent=1, ensure_ascii=False)
print('ok', len(R))
