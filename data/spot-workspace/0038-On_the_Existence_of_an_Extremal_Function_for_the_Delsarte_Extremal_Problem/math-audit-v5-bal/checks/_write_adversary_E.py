import json, os
AUD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "audit")


def R(cid, conf, ev, passes, hint, note, checks=(), alt=()):
    return {"claim_id": cid, "outcome": "NO_DEFECT_FOUND", "error_detected": False,
            "confidence": conf, "severity": None, "category": None, "defect_location": None,
            "exact_quote": None, "evidence": ev, "missing_hypothesis": None,
            "stated_elsewhere": None, "counterexample": None, "checks": list(checks),
            "passes": passes, "alternate_readings": list(alt), "prover_hint": hint,
            "prover_note": note, "new_claim_suggested": None}


rv = []
rv.append(R("C25", 0.85,
    "I audited the full proof of Theorem 8 (l. 233-311) and every step follows. There are two small gaps that are unstated but fillable. (i) $f(0)\\le 1$ is never stated before the case '0 < f(0) < 1' (l. 307). It follows from $|f|\\le 1$ a.e. (l. 251), the continuity of the corrected $f$ and the fact that nonempty open sets have positive Haar measure; $f(0)\\ge 0$ follows from positive definiteness. (ii) $D_G(\\Omega)>0$ (l. 302) is asserted without proof. It follows from the normalised $1_U*1_U$ of l. 37, whose integral is $\\lambda(U)>0$. The $L^2$-boundedness of $\\mathcal G_G(\\Omega)$ (l. 239) follows from $\\|f\\|_2^2\\le\\|f\\|_\\infty\\|f\\|_1\\le 2\\lambda_G(\\Omega)$, using $\\int f_-\\le\\int f_+\\le\\lambda_G(\\Omega)$. The typo $d\\lambda_G(\\Omega)$ (l. 302, 309) is a notation slip only.",
    {"restate": "G is a sigma-compact LCA group and Omega is closed with 0 in int Omega and lambda(Omega)<inf. Then there is f in G_G(Omega) with int f = D_G(Omega), and some D_G(Omega)-extremal sequence in G_G(Omega) converges to f uniformly on compacts.",
     "attack": "Countable discrete G: G_G(Omega) is weakly compact and the sup is attained. G=R, Omega=[-1,1]: Delsarte/Turan-type extremals are known to exist. No contradiction with known results.",
     "proof_steps": "weak sequential compactness (L2 ball, Hilbert) OK; convexity of G_G(Omega) OK; Mazur (C28) OK; extremality of h_n (C29) OK; a.e. subsequence OK; |f|<=1 a.e. OK; integrally PD (C30) OK; Rudin 1.7.3 continuous version OK; supp f_+ in Omega (C31) OK; (5),(6) give L1 (C32) OK; (7) DCT (C33) OK; limsup identity (C34) OK; D>0 GAP (fillable from l.37); f(0)<=1 GAP (fillable); normalisation contradiction OK; extremality OK; Theorem 6 applies with f_n(0)=1=f(0) OK.",
     "hypothesis_ledger": "sigma-compact: used in Rudin 1.7.3 (l.a.e. = a.e.). Omega closed: used for supp f_+ in Omega. 0 in int Omega: used for nonemptiness and D>0. lambda(Omega)<inf: used for the L2 bound and for the domination in (5),(6),(7).",
     "cross_statement": "Theorem 6 hypotheses (continuous PD f_n and f, weak L2 convergence, f_n(0)->f(0)) are all met. Lemma 7 is used in E=L2 as stated. The Bochner fact (l.64) is used for int f_n >= 0."},
    "unclear", "Not formalisable in Mathlib (needs PD functions and Rudin 1.7.3). The proof is sound informally; route it through C28-C34."))
rv.append(R("C28", 0.9,
    "Mazur's lemma (Lemma 7) is applied in $E=L^2(G)$ to $f_n\\rightharpoonup f$. The step $h_n\\in\\mathrm{conv}\\{f_i:i\\ge n\\}\\subset\\mathcal G_G(\\Omega)$ holds because $\\mathcal G_G(\\Omega)$ is convex: for $t\\in[0,1]$, $tf+(1-t)g$ is continuous, positive definite (the PD functions form a cone), integrable and equal to 1 at 0. It is also $\\le 0$ wherever both functions are $\\le 0$, so the support of its positive part lies in $\\Omega$. The weak sequential compactness claimed just before is valid: closed balls in a Hilbert space are weakly sequentially compact, and $\\mathcal G_G(\\Omega)$ lies in the ball of radius $\\sqrt{2\\lambda_G(\\Omega)}$.",
    {"restate": "If f_n in G_G(Omega) and f_n -> f weakly in L2, then there exist h_n in conv{f_i : i>=n} (a subset of G_G(Omega)) with h_n -> f in L2 norm.",
     "attack": "Convexity would be in doubt only if supp were the closure; the paper defines supp = {f != 0} (l.17), and a convex combination of nonpositive values is nonpositive anyway.",
     "proof_steps": "L2-boundedness OK (implicit); weak compactness OK; convexity OK (unstated but immediate); Mazur OK.",
     "hypothesis_ledger": "lambda(Omega)<inf is used for the L2 bound.",
     "cross_statement": "The statement of Lemma 7 matches how it is used."},
    "unclear", "Needs the class G_G(Omega). Abstractly: Mazur's lemma in Hilbert space plus convexity of the class."))
rv.append(R("C29", 0.97,
    "The bound follows from the triangle inequality and $\\sum c_k^n=1$, and the strict inequality holds. Every $k$ with $c_k^n>0$ satisfies $k\\ge n>N$, so $c_k^n|a_k-D|<c_k^n\\varepsilon$ for every positive weight, and at least one weight is positive; zero weights contribute 0 to both sides. The linearity step $\\int h_n=\\sum c_k^n\\int f_k$ is over a finite sum. Script `checks/C29_convex_comb.py` (exact rationals, zero weights allowed) output: `violations: 0 of 20000`.",
    {"restate": "If c_k>=0 has finite support, sum c_k = 1 and |a_k - D| < eps for all k in the index set, then |sum c_k a_k - D| <= sum c_k |a_k - D| < eps.",
     "attack": "Tried zero weights, a single nonzero weight, and all a_k equal to D. The strict bound holds in every case.",
     "proof_steps": "first <= is the triangle inequality OK; strict < OK (some c_k>0); = eps OK.",
     "hypothesis_ledger": "n>N ensures k>N for every k in the support.",
     "cross_statement": "Consistent with |int f_n - D| < eps, which follows from int f_n >= D - 1/n and int f_n <= D."},
    "prove", "Finset: write the sum as sum c_k (a_k - D), then Finset.abs_sum_le_sum_abs and Finset.sum_lt_sum_of_nonempty on the support, with sum c = 1.",
    checks=["checks/C29_convex_comb.py"]))
rv.append(R("C30", 0.85,
    "For $h\\in C_c(G)$, $\\int\\int f(y-x)h(x)\\overline{h(y)}\\,dx\\,dy=\\int f(z)\\psi(z)\\,dz$ with $\\psi(z)=\\int h(x)\\overline{h(x+z)}\\,dx\\in C_c(G)\\subset L^2(G)$. Weak (indeed strong) $L^2$ convergence therefore carries the nonnegative quadratic forms of the continuous PD functions $f_n$ over to $f$. The definition (l. 64) requires $f\\in L^\\infty$, and $\\|f\\|_\\infty\\le1$ was shown just before. Rudin [17, Thm 1.7.3] gives a continuous PD function equal to $f$ locally a.e., and locally a.e. means a.e. on a sigma-compact group (l. 72). The continuous version is real-valued because its imaginary part is continuous and vanishes a.e. The a.e. convergence $f_n\\to f$ survives correcting $f$ on a null set.",
    {"restate": "Let f be the L2-limit and a.e.-limit of continuous PD real functions f_n with |f_n|<=1. Then f in L^inf is integrally PD and, since G is sigma-compact, agrees a.e. with a continuous PD function.",
     "attack": "Non-sigma-compact G is excluded by hypothesis. Complex test functions h are handled by the psi identity above.",
     "proof_steps": "strong => weak OK; integrally PD OK (implicit psi argument); Rudin 1.7.3 OK; l.a.e. = a.e. OK.",
     "hypothesis_ledger": "sigma-compactness is used exactly at the Rudin 1.7.3 step.",
     "cross_statement": "Matches the preliminaries at l. 64-72."},
    "unclear", "Rudin 1.7.3 is not in Mathlib; the step is sound informally."))
rv.append(R("C31", 0.93,
    "$f_n\\le0$ on $G\\setminus\\Omega$ for all $n$ and $f_n\\to f$ a.e., so $f\\le0$ a.e. on $G\\setminus\\Omega$, which is open because Omega is closed (l. 226). Suppose $f(g_0)>0$ for some $g_0\\notin\\Omega$. By continuity there is an open $W\\ni g_0$ with $W\\subset G\\setminus\\Omega$ and $f>0$ on $W$. Nonempty open sets have positive Haar measure, which is a contradiction. Hence $\\{f>0\\}\\subset\\Omega$, i.e. $\\mathrm{supp}\\,f_+\\subset\\Omega$ with supp = $\\{\\ne0\\}$ (l. 17). The hypothesis that Omega is closed is genuinely needed: the claim can fail without it (e.g. Omega = [-1,1] minus a dense null set). It is stated in Theorem 8.",
    {"restate": "Let mu have IsOpenPosMeasure, Omega be closed, f be continuous, f_n -> f mu-a.e., and f_n <= 0 off Omega. Then f <= 0 off Omega.",
     "attack": "The claim fails for non-closed Omega, but closedness is a stated hypothesis of Theorem 8.",
     "proof_steps": "single step OK.",
     "hypothesis_ledger": "Both Omega closed and the open-positivity of Haar measure are used.",
     "cross_statement": "Consistent with the abstract's emphasis on closed Omega."},
    "prove", "isOpen_compl, the a.e. limit inequality, Continuous.isOpen_preimage, IsOpenPosMeasure.open_pos, ae_iff on the open set."))
rv.append(R("C32", 0.9,
    "(5): $0\\le f_+\\le1_\\Omega$ a.e. (from $|f|\\le1$ a.e. and C31), so $\\int f_+\\le\\lambda_G(\\Omega)$. (6): $(f_n)_-\\to f_-$ a.e. because $x\\mapsto\\max(-x,0)$ is continuous, and Fatou applies to nonnegative measurable functions. Next, $\\int(f_n)_-\\le\\int(f_n)_+$ because $\\int f_n=\\hat f_n(0)\\ge0$ (Bochner, l. 64), and $\\int(f_n)_+\\le\\lambda_G(\\Omega)$ because $(f_n)_+\\le1_\\Omega$. Hence $\\int|f|\\le2\\lambda_G(\\Omega)<\\infty$. Measurability of $\\Omega$ is implicit (abstract).",
    {"restate": "int f_+ <= lambda(Omega) and int f_- <= liminf int (f_n)_- <= liminf int (f_n)_+ <= lambda(Omega), so f is in L1.",
     "attack": "Fatou is used in the correct direction (a lower bound on the liminf); no sign issue.",
     "proof_steps": "(5) OK; Fatou OK; second inequality OK; third OK; L1 OK.",
     "hypothesis_ledger": "lambda(Omega)<inf; the Bochner fact; C31.",
     "cross_statement": "Uses C31 correctly."},
    "unclear", "The measure-theoretic core is provable (lintegral_liminf_le); the Bochner dependency C04 has to be assumed."))
rv.append(R("C33", 0.93,
    "$(f_n)_+\\to f_+$ a.e. because max(.,0) is continuous. Pointwise $0\\le(f_n)_+\\le1_\\Omega$, since |f_n|<=1 and supp (f_n)_+ is in Omega. $1_\\Omega\\in L^1$ because $\\lambda_G(\\Omega)<\\infty$. Dominated convergence gives (7).",
    {"restate": "If (f_n)_+ -> f_+ a.e., (f_n)_+ <= 1_Omega and lambda(Omega)<inf, then int (f_n)_+ -> int f_+.",
     "attack": "Nothing breaks it: the domination holds everywhere.",
     "proof_steps": "DCT OK.",
     "hypothesis_ledger": "lambda(Omega)<inf is used.",
     "cross_statement": "Consistent with (5)."},
    "prove", "MeasureTheory.tendsto_integral_of_dominated_convergence with the bound indicator Omega 1."))
rv.append(R("C34", 0.95,
    "$\\int f=\\int f_+-\\int f_-\\ge\\lim a_n-\\liminf b_n$ with $a_n=\\int(f_n)_+$ and $b_n=\\int(f_n)_-\\in[0,\\lambda_G(\\Omega)]$ (finite). The identity $\\lim a_n-\\liminf b_n=\\limsup(a_n-b_n)$ holds for convergent $a_n$ and bounded $b_n$, since $-\\liminf b=\\limsup(-b)$ and limsup is additive when one summand converges. $a_n-b_n=\\int f_n\\to D_G(\\Omega)$, so limsup = lim = D. Script `checks/C34_limsup.py` output: `osc b: 0.9978 vs 0.9978; sin b: 2.0 vs 2.0; conv b: 3.0 vs 3.0`.",
    {"restate": "If a_n -> A, b_n is bounded and a_n - b_n -> D, then A - liminf b_n = limsup(a_n - b_n) = D, and int f >= this value.",
     "attack": "Tried oscillating b_n with convergent a_n; the identity holds (script). No limsup/liminf sign slip.",
     "proof_steps": ">= OK by (8); = limsup OK; = lim OK; = D OK.",
     "hypothesis_ledger": "The bound on b_n from (6) ensures the quantities are finite.",
     "cross_statement": "Uses (7) and (8) as stated."},
    "prove", "Filter.Tendsto.limsup_eq with limsup_const_add / liminf of the negation; or directly: a_n - b_n -> D gives b_n -> A - D, so liminf b_n = A - D.",
    checks=["checks/C34_limsup.py"]))
with open(os.path.join(AUD, "adversary_E.json"), "w", encoding="utf-8") as fh:
    json.dump({"reviews": rv}, fh, indent=1, ensure_ascii=False)
print("ok", len(rv))
