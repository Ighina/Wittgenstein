import json, pathlib
A=pathlib.Path(__file__).resolve().parent.parent
paper=pathlib.Path(json.load(open(A/'audit'/'run.json',encoding='utf-8'))['paper_path']).read_text(encoding='utf-8')
Q25=r"E_k(r) \leq \frac{\|S\|_{r, \sup} r^{\delta} \gamma^{2+\delta}(r)}{2\pi} A_k^{(1+\delta)^2}(r)"
Q26=r"\int_{D^S(r)} k\,dV = \int_0^r dt \int_{C^S(t)} k\,d\sigma_r,"
Q31=r"(13) \quad \int_{C^{\mathscr{S}}(r)} \log \xi d\pi_o^r \leq (1+\delta)^2 \log T_f^{\mathscr{S}}(r) + \log \| \mathscr{S} \|_{r,\sup}"
for q in (Q25,Q26,Q31): assert q in paper, q
def rv(**k):
    base=dict(outcome="NO_DEFECT_FOUND",error_detected=False,confidence=0.85,severity=None,category=None,defect_location=None,
              exact_quote=None,evidence="",missing_hypothesis=None,stated_elsewhere=None,counterexample=None,checks=[],passes={},
              alternate_readings=[],prover_hint="prove",prover_note="",new_claim_suggested=None)
    base.update(k); return base
R=[]
R.append(rv(claim_id="C24",confidence=0.88,
 evidence=("Standard Borel lemma; no proof in paper (cited [15]). Proof: $h>0$ on $[r_0,R)$ (nondecreasing, $h(r_0)>0$). On $E'=E\\cap[r_0,R)$, $\\gamma^+<h'/h^{1+\\delta}$, so "
  "$\\int_{E'}\\gamma^+\\le\\int_{r_0}^R h'h^{-1-\\delta}=h(r_0)^{-\\delta}/\\delta$ (C^1, monotone change of variables). Put all of $(0,r_0)$ into $E_\\delta$: finite $\\gamma$-integral "
  "**provided $\\gamma\\in L^1(0,r)$ for every $r<R$** (integrable near 0). Under the weaker reading $\\gamma\\in L^1_{loc}$ of the open interval only, it fails: "
  "$R=\\infty$, $\\gamma=1/r$, $h=r$, $\\delta=1/2$: $E\\supseteq(0,1)$ and $\\int_E dr/r=\\infty$ (checks/C24_borel.py: 'weak reading: E contains (0,1.0); int_E dr/r = infinity'). "
  "That reading is uncharitable: the paper says 'integrable on (0,R)', which includes integrability at 0 (the literal $L^1(0,R)$ reading contradicts $\\int=\\infty$). Not a finding. "
  "If $\\gamma$ may be negative, '$\\int_E\\gamma<\\infty$' still holds (positive part bounded); formalise with the lintegral of ofReal gamma as in notation.md."),
 checks=["checks/C24_borel.py"],
 passes={"restate":"0<R<=inf; gamma in L^1(0,r) all r<R, int_0^R gamma=inf; h C^1 nondecreasing on (0,R), h->inf, h(r0)>0. For d>0, E={h'>h^{1+d}gamma} (plus (0,r0)) has int_E gamma^+ < inf.",
  "attack":"gamma=1/r (non-integrable at 0) breaks it; excluded by 'integrable on (0,R)'. h<=0 on (0,r0) handled by putting (0,r0) in E. R=inf, gamma=1 special case fine.",
  "proof_steps":"no proof in paper; standard proof OK",
  "hypothesis_ledger":"h->inf not needed for the bound (only h(r0)>0, monotone, C^1); integrability near 0 needed for the (0,r0) part.",
  "cross_statement":"Lemma 3.6 applies it to rA_k' and A_k, which need k>=0 for monotonicity (see C25)."},
 alternate_readings=["gamma in L^1_loc(open (0,R)) only: false (gamma=1/r, h=r)","gamma in L^1((0,r]) for all r<R: true"],
 prover_note="Bound gamma^+ by h'/h^{1+d} on E cap [r0,R), integrate (h^{-d})'; (0,r0) has finite gamma-integral by IntegrableOn (Ioc 0 r0)."))
R.append(rv(claim_id="C25",outcome="COUNTEREXAMPLE",error_detected=True,confidence=0.92,severity="critical",category="Counterexample",
 defect_location="Lemma 3.6 statement (l. 479-486), via the co-area step l. 490",
 exact_quote=Q25,
 evidence=("**Counterexample with $k>0$, $\\gamma=1$, $R=\\infty$.** $S=\\mathbb C$, $\\mathscr S=dz$ (Example 2.9), conformal Hermitian metric $ds^2=\\lambda^2|dz|^2$, $\\lambda=e^{-|z|^2}$. "
  "Then $\\|dz\\|_h=1/\\lambda=e^{|z|^2}$ (paper's convention: $\\|\\mathscr S_{x_0}\\|=|\\phi(x_0)|$ in a coordinate with $h(x_0)=1$; consistent with Lemma 2.12 since harmonic measure on $|z|=r$ is $d\\theta/2\\pi$ by conformal invariance), "
  "so $\\|\\mathscr S\\|_{r,\\sup}=e^{r^2}$. Take $k=e^{2|z|^2}$, smooth and positive, so $k\\,dV=dx\\,dy$: $E_k(r)=e^{2r^2}$, $A_k(r)=\\pi(r^2-r_0^2)/2$. "
  "Lemma 3.6 claims $e^{2r^2}\\le e^{r^2}r^\\delta(\\pi(r^2-r_0^2)/2)^{(1+\\delta)^2}/(2\\pi)$, false for all large $r$ (a set of infinite Lebesgue = $\\gamma$-measure). "
  "checks/C25_counterexample.py, $r_0=1$: delta=1: r=5 ratio E/bound = 44797, r=10: 2.9e34; delta=3: r=10: 1.4e6, r=20: 7.2e125; delta=0.1: r=4: 1.06e6. "
  "**Cause:** the co-area formula at l. 490 omits the weight $1/|\\nabla|L||=1/\\|\\mathscr S\\|_h$ (the paper's own Lemma 2.12 proof shows $\\partial|L|/\\partial n=\\|\\mathscr S\\|$). Correctly $(rA_k')'=\\int_{C(r)}k\\,d\\sigma_r/\\|\\mathscr S\\|=2\\pi r\\int k\\|\\mathscr S\\|^{-2}d\\pi\\ge 2\\pi r\\,\\|\\mathscr S\\|_{r,\\sup}^{-2}E_k$, giving the bound with $\\|\\mathscr S\\|^2_{r,\\sup}$; the example satisfies that corrected bound (script column 'True'). "
  "**Second, independent defect: $k\\ge0$ missing.** Signed radial $k$ on Euclidean $\\mathbb C$ with $\\int_{D(t)}k=t^2(1+\\tfrac12\\sin e^t)>0$ gives $A_k>0$ but $E_k(r)=\\phi(r)\\approx r e^r\\cos(e^r)/(4\\pi)$; checks/C25_signed_k.py, $\\delta=1$: fraction of $r\\in[40,43)$ with $E_k>$RHS $\\approx0.50$ per unit interval, so infinite measure. "
  "The proof needs $k\\ge0$ (Lemma 3.5 requires $rA_k'$, $A_k$ nondecreasing) and also $A_k\\to\\infty$; neither is stated (l. 473, 479). The only application ($k=\\xi\\ge0$, Thm 3.4) satisfies $k\\ge0$. "
  "Downstream: Thm 3.4/I/II survive because $O(\\log\\|\\mathscr S\\|_{r,\\sup})$ absorbs the factor 2, but (13) as written is false (see C31)."),
 missing_hypothesis="k >= 0 (and A_k(r) -> infinity as r -> R) - secondary; the primary defect is the power of ||S||_{r,sup} (should be 2).",
 counterexample="S=C, form dz, metric e^{-2|z|^2}|dz|^2, k=e^{2|z|^2}, gamma=1, any delta>0: E_k=e^{2r^2} > e^{r^2} r^delta (pi(r^2-r0^2)/2)^{(1+delta)^2}/(2pi) for all large r.",
 checks=["checks/C25_counterexample.py","checks/C25_signed_k.py","checks/C26_coarea.py"],
 passes={"restate":"For every S-exhausted (S,h;S), gamma as in L3.5, k in L^1_loc(S), d>0: E_k(r) <= ||S||_{r,sup} r^d gamma^{2+d} A_k^{(1+d)^2}/(2pi) outside E with int_E gamma<inf.",
  "attack":"Non-flat conformal metric with ||S|| growing breaks the ||S|| power; signed k breaks monotonicity.",
  "proof_steps":"co-area l.490 WRONG (missing 1/||S||); (rA')'=int k dsigma WRONG, '>= 2pi r/||S||_sup E_k' then wrong power; Lemma 3.5 to rA' GAP (needs k>=0, C^1, ->inf); algebra l.498 OK.",
  "hypothesis_ledger":"k>=0 used but not stated; A_k->inf used (Lemma 3.5) not stated; rA_k' C^1 requires continuity of t->int_{C(t)}k, not given by L^1_loc.",
  "cross_statement":"Lemma 2.12 proof gives |grad|L||=||S||, contradicting l.490 unless ||S||=1. Theorem 3.7 (l.568, C33) repeats the same co-area omission."},
 alternate_readings=["If h is normalised so ||S||==1 (Remark 1.1 metric), the lemma is true for k>=0 with A_k->inf"],
 prover_hint="refute",
 prover_note="Planar witness: L=id, metric lam=e^{-|z|^2}, k=e^{2|z|^2}; reduce to the 1-D inequality e^{2r^2} > e^{r^2} r^d (pi(r^2-1)/2)^{(1+d)^2}/(2pi) for r >= r*(d)."))
R.append(rv(claim_id="C26",outcome="COUNTEREXAMPLE",error_detected=True,confidence=0.93,severity="critical",category="Calculus/Proof error",
 defect_location="proof of Lemma 3.6, first display (l. 490) and second display (l. 494)",
 exact_quote=Q26,
 evidence=("Co-area with $u=|L|$: $\\int_{D(r)}k\\,dV=\\int_0^r dt\\int_{C(t)}k\\,|\\nabla u|^{-1}d\\sigma_t$, and $|\\nabla|L||_h=\\|\\mathscr S\\|_h$ (the paper's own Lemma 2.12 proof: $\\partial|L|/\\partial\\vec n=|\\phi|=\\|\\mathscr S\\|$). "
  "The weight is dropped. Witness: $S=\\mathbb C$, $dz$, constant metric $ds^2=\\lambda^2|dz|^2$ ($\\|dz\\|=1/\\lambda$), $k=1$: true LHS $=\\pi\\lambda^2r^2$, paper's RHS $=\\pi\\lambda r^2$ (checks/C26_coarea.py: 'lam=2, r=1: 4*pi vs 2*pi'). "
  "Consequently $\\frac{d}{dr}(rA_k')=\\int_{C(r)}k\\,d\\sigma_r/\\|\\mathscr S\\|=2\\pi r\\int k\\|\\mathscr S\\|^{-2}d\\pi_o^r\\ge \\frac{2\\pi r}{\\|\\mathscr S\\|^2_{r,\\sup}}E_k(r)$ (for $k\\ge0$), not $\\frac{2\\pi r}{\\|\\mathscr S\\|_{r,\\sup}}E_k$. "
  "The paper's inequality fails e.g. for $\\lambda=e^{-|z|^2}$, $k=e^{2|z|^2}$: $(rA')'=2\\pi r$ while $\\frac{2\\pi r}{\\|S\\|_{r,\\sup}}E_k=2\\pi r e^{r^2}$. Also the inequality needs $k\\ge0$, unstated. "
  "The equality is correct only when $\\|\\mathscr S\\|\\equiv1$ (e.g. Euclidean $\\mathbb C$, $\\mathbb D$, or the Remark 1.1 metric)."),
 missing_hypothesis="k >= 0 for the inequality step",
 counterexample="C, dz, metric 4|dz|^2 (lambda=2), k=1, r=1: int_D k dV = 4pi but int_0^1 dt int_{C(t)} k dsigma_t = 2pi.",
 checks=["checks/C26_coarea.py"],
 passes={"restate":"int_{D(r)} k dV = int_0^r dt int_{C(t)} k dsigma_t, hence (rA_k')' = int_{C(r)} k dsigma_r >= 2pi r E_k/||S||_{r,sup}.",
  "attack":"constant-scaled flat metric gives factor lambda discrepancy.",
  "proof_steps":"co-area WRONG (weight); derivative step OK given the (wrong) formula; Lemma 2.12 substitution OK; inequality needs k>=0 (GAP).",
  "hypothesis_ledger":"k>=0 needed for '>=' with sup; continuity of t->int_{C(t)} k for differentiating.",
  "cross_statement":"contradicts Lemma 2.12 proof (|grad|L||=||S||). Same omission at l.568 (Theorem 3.7, C33)."},
 prover_hint="refute",prover_note="Constant metric lambda=2 on C, k=1, r=1: compute both sides in polar coordinates (4pi vs 2pi)."))
R.append(rv(claim_id="C27",confidence=0.85,
 evidence=("Pure algebra is correct: $E\\le\\frac{s}{2\\pi r}(rA')'\\le\\frac{s}{2\\pi r}(rA')^{1+\\delta}\\gamma\\le\\frac{s}{2\\pi r}(rA^{1+\\delta}\\gamma)^{1+\\delta}\\gamma=\\frac{s\\,r^\\delta\\gamma^{2+\\delta}A^{(1+\\delta)^2}}{2\\pi}$, using $rA'\\ge0$ and monotonicity of $x\\mapsto x^{1+\\delta}$; exceptional set = union of the two, finite $\\gamma$-integral. "
  "checks/C27_algebra.py: max E/bound over 2e5 random admissible instances = 0.965 (<=1). "
  "Applicability caveats (belong to C25): Lemma 3.5 to $rA_k'$ and $A_k$ needs $k\\ge0$, $C^1$-ness of $rA_k'$, and $rA_k'\\to\\infty$, $A_k\\to\\infty$ - not stated. The input $(rA')'\\ge 2\\pi rE/s$ with $s=\\|\\mathscr S\\|_{r,\\sup}$ is false (C26); with the corrected $s=\\|\\mathscr S\\|^2_{r,\\sup}$ the same algebra gives the corrected lemma."),
 checks=["checks/C27_algebra.py"],
 passes={"restate":"r,s,gamma,A>0, A'>=0, (rA')'<=(rA')^{1+d}gamma, A'<=A^{1+d}gamma, (rA')'>=2pi r E/s => E <= s r^d gamma^{2+d} A^{(1+d)^2}/(2pi).",
  "attack":"random instances; boundary A'=0 gives E<=0 fine.","proof_steps":"substitution OK; power monotonicity OK",
  "hypothesis_ledger":"needs rA'>=0 (from k>=0)","cross_statement":"premise from C26 has wrong power of ||S||; Lemma 3.5 hypotheses unverified for A_k"},
 prover_note="Chain the three inequalities; Real.rpow_le_rpow with rA'>=0, then rpow_mul / mul_rpow for exponent (1+d)^2."))
R.append(rv(claim_id="C31",outcome="PROOF_DEFECT",error_detected=True,confidence=0.82,severity="minor",category="Calculus/Proof error",
 defect_location="proof of Theorem 3.4, l. 589 and (13) (l. 610): coefficient of log ||S||_{r,sup}",
 exact_quote=Q31,
 evidence=("(13) inherits Lemma 3.6's wrong power of $\\|\\mathscr S\\|_{r,\\sup}$ (C25/C26: co-area weight $1/\\|\\mathscr S\\|$ dropped). The correct derivation gives $2\\log\\|\\mathscr S\\|_{r,\\sup}$. "
  "Instance where (13) as written fails: $S=\\mathbb C$, $dz$, $h=e^{-2|z|^2}/2$ (so $\\log\\|\\mathscr S\\|_{r,\\sup}=r^2+$const, and $\\log\\xi=\\log\\xi_{eucl}+2|z|^2+$const), $f=e^z$, $a_j=0,1,-1$, $\\gamma=1$, $\\delta=0.5$. "
  "checks/C31_eq13_instance.py (circle means, 2e6 nodes): LHS-RHS = 30.6, 71.6, 155.3, 271.1, 417.7 at r = 5.3, 8.3, 12.3, 16.3, 20.3, i.e. about $r^2$+O(log r), unbounded, so no O(1) closes it; with coefficient 2 the gap is about 2.5-5.6 (log-size). "
  "Other steps OK: Jensen ($d\\pi$ probability), $f^*\\Phi=\\xi\\,dV/\\pi$ so l.592 '=' is off by a factor $\\pi$ inside the log (absorbed in O(1)); change of variables and Fubini fine; $\\int N_f(r,\\zeta)\\Phi\\le T_f+\\int m_f(r_0,\\zeta)\\Phi = T_f+O(1)$ (FMT with the $r_0$ normalisation; $\\int\\Phi=1$). "
  "Theorem 3.4's final statement survives since $O(\\log\\|\\mathscr S\\|_{r,\\sup})$ absorbs the factor 2. Severity minor: explicit-constant error only."),
 counterexample="C, dz, h=e^{-2|z|^2}/2, f=exp, a=0,1,-1, gamma=1, delta=1/2: LHS(13)-RHS(13) ~ r^2.",
 checks=["checks/C31_eq13_instance.py","checks/C25_counterexample.py"],
 passes={"restate":"outside E_d: int_{C(r)} log xi dpi <= (1+d)^2 log T_f + log||S||_{r,sup} + (2+d) log gamma + d log r + O(1).",
  "attack":"metric with ||S|| growing like e^{r^2}: both sides computed in planar model.",
  "proof_steps":"Jensen OK; Lemma 3.6 application WRONG (lemma false, coefficient 1 should be 2); '=' l.592 OK up to constant pi; n_f change of variables OK; Fubini OK; <= c0 T_f OK up to O(1).",
  "hypothesis_ledger":"log(c0 T_f + c) <= log T_f + O(1) needs T_f bounded below by a positive constant; near r0 (T_f -> 0) those r can be put in E_delta.",
  "cross_statement":"depends on C25 (false as stated)."},
 prover_hint="refute",prover_note="Not formalisable; informal witness: exp on C with metric e^{-2|z|^2}|dz|^2 shows LHS-RHS ~ r^2; fix is 2 log||S||_{r,sup}."))
R.append(rv(claim_id="C34",confidence=0.96,
 evidence=("$\\int_0^r t\\log(r/t)dt=r^2\\int_0^1 s\\log(1/s)ds=r^2/4$. checks/C34_C41_integrals.py: 'C34: int_0^r t log(r/t) dt = r**2/4  equals r^2/4: True'. "
  "Note for the orchestrator (not this claim): the surrounding chain l.568-574 (C33) repeats the co-area omission of l.490 - correctly $\\int_{D(r)}g_rK\\,dV=\\int_0^rdt\\int_{C(t)}g_rK\\,d\\sigma_t/\\|\\mathscr S\\|$, giving $-Cr^2/(4\\|\\mathscr S\\|^2_{r,\\inf})$, so the stated bound $-Cr^2/(4\\|\\mathscr S\\|_{r,\\inf})$ is not justified when $\\|\\mathscr S\\|_{r,\\inf}<1$. Route to C33."),
 checks=["checks/C34_C41_integrals.py"],
 passes={"restate":"r>0: int_0^r t log(r/t) dt = r^2/4","attack":"r->0 fine; integrand integrable at 0","proof_steps":"integration by parts OK","hypothesis_ledger":"r>0","cross_statement":"enclosing chain (C33) has a co-area weight error"},
 prover_note="Substitute t=rs or use the antiderivative t^2/2 log(r/t)+t^2/4 with the limit at 0 (improper integral)."))
R.append(rv(claim_id="C40",confidence=0.85,
 evidence=("Specialisation of Theorem I to $\\mathbb D$, $dz$, Euclidean metric: $\\|dz\\|\\equiv1$ so $\\log\\|\\mathscr S\\|_{r,\\sup}=0$ and the co-area defect of C25/C26 is invisible; $K=0$ so $T(r,\\mathscr R)=0$; $\\gamma=1/(1-r)$ admissible (C41); $\\delta\\log r\\le0$ on (0,1) is harmless in an upper bound. "
  "This is the classical Nevanlinna SMT on the disc (error $O(\\log T+\\log\\frac1{1-r})$ outside $E$ with $\\int_E\\frac{dr}{1-r}<\\infty$), true for every nonconstant meromorphic $f$; when $T_f$ is bounded the inequality holds trivially near $r=1$, and $r\\le r_0$ (where $T\\le0$) can be put into $E_\\delta$. "
  "Side note: Theorem 3.4 (l.463) is stated with $N_f$, Theorem I with $\\overline N_f$; the proof (l.542) gives $\\overline N$, so Corollary II's $\\overline N$ is supported. $T_f$ here is the paper's $T^{\\mathscr S}_f$ from $r_0$, equal to the classical one up to O(1)."),
 passes={"restate":"f nonconstant meromorphic on D, distinct a_1..a_q in C, d>0: (q-2)T_f <= sum Nbar(r,a_j)+O(log T_f+log 1/(1-r)) outside E with int_E dr/(1-r)<inf.",
  "attack":"bounded-type f (T bounded): RHS->inf as r->1, fine; q<=2 trivial.","proof_steps":"no proof; specialisation of Thm I OK",
  "hypothesis_ledger":"Euclidean metric removes ||S|| and Ricci terms","cross_statement":"Thm I relies on C31/C25 which are wrong only in the ||S|| exponent; ||S||=1 here"},
 prover_note="Classical; informal only. Route via Theorem I with ||dz||=1, K=0, gamma=1/(1-r)."))
R.append(rv(claim_id="C41",confidence=0.96,
 evidence=("$\\int_0^\\rho\\frac{ds}{1-s}=-\\log(1-\\rho)<\\infty$ for $\\rho<1$ and $\\to\\infty$ as $\\rho\\to1^-$ (checks/C34_C41_integrals.py; sympy prints the branch form '-log(rho - 1) + I*pi' = $-\\log(1-\\rho)$; limit oo). "
  "So $\\gamma$ is integrable on $(0,\\rho]$ for every $\\rho<1$ with $\\int_0^1\\gamma=\\infty$, matching the charitable reading of 'integrable on $(0,R)$' (literal $L^1(0,1)$ is impossible together with $\\int=\\infty$ for any $\\gamma$)."),
 checks=["checks/C34_C41_integrals.py"],
 passes={"restate":"gamma(r)=1/(1-r): IntegrableOn (Ioc 0 rho) for rho<1, lintegral over (0,1) = top","attack":"endpoints fine; gamma>0","proof_steps":"direct","hypothesis_ledger":"none","cross_statement":"consistent with Lemma 3.5 reading (C24)"},
 prover_note="Continuous on [0,rho] => integrable; lintegral of ofReal(1/(1-r)) on (0,1) is top via -log(1-r) -> inf (monotone convergence)."))
out=A/'audit'/'adversary_b4.json'
json.dump({"reviews":R},open(out,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print("wrote",out,len(R))
