import json, sys
paper = open(sys.argv[1], encoding='utf-8').read()
out = sys.argv[2]
Q10 = r"By the maximum principle of heat-type equations, we conclude that the solution \( I_A^2 \) of the PDE (2.5) satisfies"
Q14 = r"We will show that \( \kappa \) satisfies"
Q16 = r"by Proposition 3.1, at \( t = T \) we have \( I_A^2 \geq \frac{1}{1 + e^{-BT - C}} \)"
Q17 = r"since the inequality (2.4) is tight for \( A \to 0 \), we can choose \( A \) sufficiently small such that"
for q in [Q10, Q14, Q16, Q17]:
    assert q in paper, q
C17OUT = ("k0=2 kT=2 T=1: no grid A in (0,2pi) with lb>=f_T; A=0.1: lb-f_T=-0.00802, 1-lb=0.00802, 1-f_T=5.8e-57; "
          "A=0.01: lb-f_T=-0.000796; A=0.001: lb-f_T=-7.96e-5. k0=3 kT=1.0001 T=2: A=0.001: lb-f_T=-7.96e-9.")
blank = dict(missing_hypothesis=None, stated_elsewhere=None, counterexample=None,
             alternate_readings=[], new_claim_suggested=None)
R = []


def add(**kw):
    d = dict(blank)
    d.update(kw)
    R.append(d)


maxp_arg = (r"Small-geodesic-disk expansion (checks/C12_disk_expansion.py: $L^2-(4\pi A-KA^2)=O(r^6)=O(A^3)$) gives, at the max point at time $T$, "
            r"$I_A^2(T)\le 1-\frac{(\kappa(T)-1)A}{4\pi-A}+O(A^2)$. With $B=B(A)\ge(4\pi-A)/A$ and the $C$ of l. 87, $1-f(T)\le e^{-C}e^{-BT}=O(A\,e^{-(4\pi-A)T/A})$, "
            r"smaller than any power of $A$. Hence $f(T)>I_A^2(T)$ for all small $A$ whenever $\kappa(T)>1$. For any non-round initial metric $\kappa(0)>1$ (Gauss-Bonnet), so $\kappa(T)>1$ for all small $T>0$ by continuity: "
            r"the comparison $I_A^2(t)\ge 1/(1+e^{-B(A)t-C})$ with $B=B(A)$ and the admissible $C$ is false for every non-round flow. checks/C17_tightness_gap.py: " + C17OUT)

add(claim_id="C10", outcome="PROOF_DEFECT", error_detected=True, confidence=0.85, severity="critical",
    category="Invalid inference",
    defect_location="proof of Proposition 3.1, l. 71-75 (maximum-principle comparison)", exact_quote=Q10,
    evidence=(r"The proof fixes $B:=\frac{A^2+(4\pi-A)^2}{A(4\pi-A)}$ and a $C$ with $I_A^2(0)\ge 1/(1+e^{-C})$ and claims $I_A^2(t)\ge f(t)=1/(1+e^{-Bt-C})$ by 'the maximum principle'. "
              r"$f$ solves only the ODE $\partial_t\ln f=B(1-f)$; since $B$ and $C$ depend on $A$, $f$ is not shown to be a subsolution of (2.5) (the $\partial_r^2\ln f$ term and the boundary behaviour at $A\to0,4\pi$ are never checked), so no comparison principle applies. "
              r"Worse, the conclusion is false: " + maxp_arg + r" Theorem 3.2 (l. 99) uses exactly this $B(A)$, so the false version is the one consumed. "
              r"Under the literal statement (some $B>0$, $C$ depending on $A$) the claim is plausibly true, but only as a consequence of the known exponential convergence (the theorem being proved), and then it is useless for l. 99."),
    checks=["checks/C11_ode_solution.py", "checks/C12_disk_expansion.py", "checks/C17_tightness_gap.py"],
    passes={"restate": "For each A in (0,4pi): exist B>0, C with I_A^2(t) >= 1/(1+e^{-Bt-C}) for all t>=0; the proof asserts it with B=B(A) and any C fitting t=0.",
            "attack": "Literal (B free) version: plausibly true via known convergence. Proof's version (B=B(A)): false for every non-round flow at small A, small T>0.",
            "proof_steps": "pick C at t=0: OK (I_A^2(0)>0); ODE solution: OK (sympy residual 0); maximum-principle comparison: WRONG (f not a subsolution of (2.5); conclusion contradicts small-disk expansion).",
            "hypothesis_ledger": "Long-time existence implicit; regularity of I_A / weak sense of (2.5) implicit; boundary control in A absent.",
            "cross_statement": "With tightness of (2.4) (C04) the proof's version forces kappa(T)<=1 for all T>0, contradicting C06 (kappa>1 for non-round)."},
    alternate_readings=["B arbitrary positive (literal): plausibly true, not proved non-circularly",
                        "B=B(A) as in the proof and as used at l. 99: false"],
    prover_hint="unclear",
    prover_note="Not formalizable (isoperimetric-profile PDE); the proof's B(A)-version is refutable by small-disk asymptotics vs e^{-B(A)T}.")

add(claim_id="C11", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.97, severity=None, category=None,
    defect_location=None, exact_quote=None,
    evidence=r"sympy: $\frac{d}{dt}\ln f-B(1-f)=0$ and $f(0)-1/(1+e^{-C})=0$ for $f=1/(1+e^{-Bt-C})$.",
    checks=["checks/C11_ode_solution.py"],
    passes={"restate": "f(t)=1/(1+e^{-Bt-C}) solves (ln f)'=B(1-f), f(0)=1/(1+e^{-C}).",
            "attack": "symbolic residual zero for all real B, C", "proof_steps": "differentiation OK",
            "hypothesis_ledger": "none needed", "cross_statement": "ODE correct; its use in C12 is the defect"},
    prover_hint="prove", prover_note="Differentiate -log(1+exp(-B t - C)); field_simp/ring.")

add(claim_id="C12", outcome="PROOF_DEFECT", error_detected=True, confidence=0.85, severity="critical",
    category="Invalid inference", defect_location="proof of Proposition 3.1, l. 71-75", exact_quote=Q10,
    evidence=(r"The step concludes $I_A^2\ge f$ from $I_A^2(0)\ge f(0)$ and 'the maximum principle of heat-type equations'. A comparison principle needs $f$ to be a subsolution of (2.5), $\partial_t\ln f\le\partial_r^2\ln f+B(1-f)$, plus boundary control. Here $\partial_t\ln f=B(1-f)$, so it needs $\partial_r^2\ln f\ge0$, never checked, and $f$ depends on $A$ through $B(A)$, $C(A)$. The conclusion is in fact false: " + maxp_arg),
    checks=["checks/C12_disk_expansion.py", "checks/C17_tightness_gap.py"],
    passes={"restate": "I_A^2(0)>=f(0) and f solves the ODE => I_A^2(t)>=f(t) for all t, with B=B(A).",
            "attack": "small-A asymptotics: 1-I_A^2(T) ~ (kappa(T)-1)A/4pi while 1-f(T)=O(A e^{-4piT/A}); fails whenever kappa(T)>1",
            "proof_steps": "comparison principle invocation: WRONG (no subsolution check; A-dependent coefficients/constants; no boundary analysis)",
            "hypothesis_ledger": "needs f subsolution of (2.5) and boundary dominance in A; neither stated nor true",
            "cross_statement": "Combined with C04 tightness it yields kappa(T)<=1 for all T>0, contradicting C06."},
    prover_hint="unclear",
    prover_note="Not formalizable; refute informally via geodesic-disk expansion L^2=4piA-KA^2+O(A^3) vs exponentially small 1-f(T).")

add(claim_id="C13", outcome="PROOF_DEFECT", error_detected=True, confidence=0.88, severity="critical",
    category="Invalid inference", defect_location="proof of Theorem 3.2, l. 81-103 (estimate (3.2) and its derivation)",
    exact_quote=Q14,
    evidence=(r"The statement (normalized Ricci flow on $S^2$ converges to the round metric) is a known true theorem (Hamilton, Chow; Andrews-Bryan). The paper's proof is invalid: it rests on (3.2), which is false (C14: a metric with a curvature plateau at its maximum has $\dot\kappa(0)=2\kappa_0(\kappa_0-1)>0$), derived from Prop. 3.1 with $B=B(A)$, which is false (C10/C12); and the argument proves too much: l. 91-99 never use the contradiction hypothesis, and since $B(A)\to\infty$ the LHS of (3.3) tends to 0, giving $\kappa(T)\le1$ for every $T>0$, i.e. instant roundness, impossible for non-round data."),
    checks=["checks/C14_curvature_evolution.py", "checks/C17_tightness_gap.py"],
    passes={"restate": "Normalized RF on S^2 (area 4pi) exists for all t and converges smoothly to K=1.",
            "attack": "statement true by literature",
            "proof_steps": "(3.2) WRONG (C14); Prop 3.1 application WRONG (C10, C12, C16); tightness step WRONG (C17); A->0 limit sloppy (B->inf); final citation of [7, Sect. 5] uses only an upper bound on kappa",
            "hypothesis_ledger": "long-time existence used, not proved",
            "cross_statement": "Argument yields kappa(T)<=1, contradicting C06 for non-round metrics."},
    prover_hint="unclear", prover_note="Statement true (known theorem) but beyond Mathlib; the paper's proof does not establish it.")

add(claim_id="C14", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.9, severity="critical",
    category="Counterexample", defect_location="proof of Theorem 3.2, estimate (3.2), l. 81-85", exact_quote=Q14,
    evidence=(r"Under $\partial_t g=2(1-K)g$, $\partial_t K=\Delta K+2K(K-1)$ (sympy residual 0, checks/C14_curvature_evolution.py). Take a smooth rotationally symmetric metric on $S^2$ of area $4\pi$ whose curvature equals its maximum $\kappa_0>1$ on an open disk (curvature plateau, e.g. a spherical cap of curvature $\kappa_0$ glued smoothly to a flatter region with $K\le\kappa_0$). At plateau points $\Delta K=0$, so $\partial_tK|_{t=0}=2\kappa_0(\kappa_0-1)>0$ and $\kappa(t)>\kappa_0$ for small $t>0$, while (3.2) demands $\kappa(t)\le1+(\kappa_0-1)e^{-2t}<\kappa_0$. Script output: kappa0=2: dK/dt at plateau = 4 vs d/dt of bound = -2; kappa0=11/10: 11/50 vs -1/5. "
              r"More generally (3.2) at $t=0^+$ requires $\Delta K(x_{\max})\le-2(\kappa_0^2-1)$, a condition the paper never assumes."),
    counterexample="Smooth metric on S^2, area 4pi, with K identically equal to its maximum kappa0>1 on an open set: kappa(t) > kappa0 > 1+(kappa0-1)e^{-2t} for small t>0.",
    checks=["checks/C14_curvature_evolution.py"],
    passes={"restate": "For every initial metric on S^2: kappa(t)-1 <= (kappa(0)-1)e^{-2t} for all t>=0.",
            "attack": "plateau metric: kappa increases initially at rate 2kappa0(kappa0-1)>0",
            "proof_steps": "by contradiction via C15-C20; C16/C17 WRONG (Prop 3.1 strong version false; tightness misused); the argument would prove kappa(T)<=1 for all T>0",
            "hypothesis_ledger": "no hypothesis restricts the initial metric",
            "cross_statement": "contradicts the curvature evolution equation of (2.1)"},
    prover_hint="refute",
    prover_note="Witness: curvature-plateau metric; dK/dt = 2K(K-1) > 0 where Lap K = 0 at the max. Not Mathlib-formalizable (Ricci flow).")

add(claim_id="C15", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.95, severity=None, category=None,
    defect_location=None, exact_quote=None,
    evidence=r"sympy: $\frac{4\pi A-\kappa_0A^2}{4\pi A-A^2}-\frac{1}{1+E}=0$ with $E=\frac{(\kappa_0-1)A^2}{4\pi A-\kappa_0A^2}$. Needs $\kappa_0>1$ for $C=-\ln E$ to exist; $\kappa_0=1$ (round) cannot violate (3.2), so the contradiction hypothesis excludes it implicitly. $I_A^2\ge$ lb at $t=0$ is (2.4).",
    checks=["checks/C15_initial_identity.py"],
    passes={"restate": "kappa0>1, A in (0,4pi/kappa0): lb(kappa0) = 1/(1+E), E>0.",
            "attack": "identity exact; E>0 iff kappa0>1 and A<4pi/kappa0", "proof_steps": "algebra OK",
            "hypothesis_ledger": "kappa0>1 implicit; satisfied under the contradiction hypothesis",
            "cross_statement": "consistent with (2.4)"},
    prover_hint="prove", prover_note="field_simp with 4piA-kappa0 A^2>0 and 4piA-A^2>0; ring.")

add(claim_id="C16", outcome="PROOF_DEFECT", error_detected=True, confidence=0.8, severity="critical",
    category="Misapplied result", defect_location="proof of Theorem 3.2, l. 91", exact_quote=Q16,
    evidence=(r"Proposition 3.1 as stated only asserts existence of some $B>0$, $C$ (depending on $A$). Line 91 applies it with the $C$ chosen at l. 87 and (l. 99) with $B=B(A)$: the universal, specified-constant version that only the (invalid) proof of Prop. 3.1 asserts. That version is false: " + maxp_arg + r" So $I_A^2(T)\ge 1/(1+e^{-BT-C})$ with these constants fails for all small $A$ for every non-round flow, independently of the contradiction hypothesis."),
    checks=["checks/C17_tightness_gap.py", "checks/C12_disk_expansion.py"],
    passes={"restate": "I_A^2(T) >= 1/(1+e^{-B(A)T-C(A)}) with C from l. 87.",
            "attack": "false at small A whenever kappa(T)>1",
            "proof_steps": "invocation of Prop 3.1 with prescribed B, C: WRONG (statement is existential; strong version false)",
            "hypothesis_ledger": "needs the strong Prop 3.1",
            "cross_statement": "Prop 3.1 statement (exists B, C) vs use (given B=B(A), given C) mismatch"},
    alternate_readings=["Prop 3.1 read as 'for every C fitting t=0, with B=B(A)' (as its proof suggests): the application formally matches, but that proposition is false"],
    prover_hint="unclear", prover_note="Not formalizable; the inequality is refuted informally by small-disk asymptotics.")

add(claim_id="C17", outcome="PROOF_DEFECT", error_detected=True, confidence=0.8, severity="critical",
    category="Invalid inference", defect_location="proof of Theorem 3.2, l. 91-93", exact_quote=Q17,
    evidence=(r"From $I_A^2(T)\ge f_T$ and $I_A^2(T)\ge \mathrm{lb}_T$ with 'tightness' ($I_A^2(T)=\mathrm{lb}_T+O(A^2)$, only asymptotically) one cannot infer $\mathrm{lb}_T\ge f_T$; tightness is a first-order statement, not equality. As a pure real-number claim the displayed inequality is false for every small $A$ whenever $\kappa(T)>1$: $1-\mathrm{lb}_T\sim(\kappa(T)-1)A/4\pi$ while $1-f_T\le E e^{-B(A)T}$ is exponentially small in $1/A$. checks/C17_tightness_gap.py: " + C17OUT + r" (k0=2, kT=2, T=1 satisfies the contradiction hypothesis $\kappa(T)-1>(\kappa(0)-1)e^{-2T}$). Grid points with lb>=f_T occur only near the upper end of the A-range, never as A->0. Root cause is the false Prop. 3.1 input (C10/C12); this step additionally treats asymptotic tightness as an exact inequality."),
    counterexample="kappa(0)=2, kappa(T)=2, T=1: for every A in (0, 2pi) on a 2000-point grid, (4piA-2A^2)/(4piA-A^2) < 1/(1+e^{-B(A)}E(A)); e.g. A=0.01 gap -7.96e-4.",
    checks=["checks/C17_tightness_gap.py"],
    passes={"restate": "Eventually as A->0+: lb_T(A) >= 1/(1+e^{-B(A)T}E(A)) given kappa0>1, kappa(T)-1>(kappa0-1)e^{-2T}.",
            "attack": "numeric: inequality fails for all small A in every tested instance with kappa(T)>1",
            "proof_steps": "'tight for A->0' => exact inequality: WRONG",
            "hypothesis_ledger": "uses I_A^2(T)>=f_T (false input) and asymptotic tightness",
            "cross_statement": "tightness (C04) is accurate to O(A^2); the needed margin is O(A)"},
    prover_hint="refute",
    prover_note="Real-analysis statement: lb_T - f_T ~ -(kT-1)A/(4pi) < 0 as A->0+; witness kappa0=kT=2, T=1.")

json.dump({"reviews": R}, open(out, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print("ok", len(R))
