import json, os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = open(os.path.join(os.path.dirname(D), 'paper.md'), encoding='utf8').read()
Q46 = r"\geq \int_{\mathscr{R}} (T_{f,\omega}^{\mathscr{S}}(r) + O(1)) K'(\zeta) \omega(\zeta)"
Q47 = r"(17) \quad \frac{1}{2} \int_{C^{\mathscr{S}}(r)} \log \xi \, d\pi_o^r \geq (q - 2 + 2g) T_{f,\omega}^{\mathscr{S}}(r) - \sum_{j=1}^q \bar{N}_f^{\mathscr{S}}(r, a_j)"
Q44 = r"Since $C_1\omega_{FS} \leq \omega \leq C_2\omega_{FS}$ for two suitable positive constants, then we can confirm the theorem by using the conclusion proved in Theorem 3.4."
Q43 = r"Fix a positive (1,1)-form \( \omega \) on \( \mathscr{R} \)."
Q42 = r"Fix a positive \((1,1)\)-form \(\omega\) on \(\mathscr{R}\). Let \(\gamma\) be an integrable function"
for q in [Q46, Q47, Q44, Q43, Q42]:
    assert q in P, q[:50]
cex = ("S = C (dz-exhausted, flat, so T(r,R)=0), R = P^1 (g=0), omega = c*omega_FS with c=2, f = e^z, "
       "a = 0, infinity, 1 (q=3). Then (q-2+2g)T_{f,omega}(r) = 2r/pi + O(1) while sum Nbar = r/pi + O(1): "
       "the gap (c-1)r/pi is not O(log T + delta log r).")
script_out = ("checks/C43_unnormalized_omega.py: c=1 r=10000: (q-2)T_omega=3182.4 sum Nbar=3183.1 gap=-0.7; "
              "c=2 r=1000: 636.5 vs 318.3 gap=318.2; c=2 r=10000: 6364.8 vs 3183.1 gap=3181.7 (log T=8.76); "
              "c=10 r=10000: gap=28640.9.")


def mh(cid, quote, loc):
    return {
        "claim_id": cid, "outcome": "MISSING_HYPOTHESIS", "error_detected": True, "confidence": 0.75,
        "severity": "minor", "category": "Missing hypothesis", "defect_location": loc, "exact_quote": quote,
        "evidence": (
            "The statement fixes an arbitrary positive $(1,1)$-form $\\omega$ but never normalises "
            "$\\int_{\\mathscr R}\\omega=1$. Scaling $\\omega\\mapsto c\\omega$ multiplies $T_{f,\\omega}$ by $c$ and "
            "leaves $\\bar N_f(r,a_j)$ unchanged, so the inequality cannot hold for every $c$. Witness: " + cex +
            " Script: " + script_out + " The proof visibly needs the normalisation: Chern's (14) "
            "$2dd^c\\log u_a=\\omega-\\delta_a$ is impossible unless $\\int\\omega=\\int\\delta_a=1$ (integrate over "
            "compact $\\mathscr R$); the FMT with $u_a$ and the $g=0$ reduction rely on it. Not stated anywhere in "
            "the paper (assumptions.md I4). With $\\int\\omega=1$ the theorem is the standard SMT and holds (the "
            "proof has the local, repairable defects reported on C44, C46, C47)."),
        "missing_hypothesis": "int_R omega = 1 (omega normalised to total mass 1)", "stated_elsewhere": None,
        "counterexample": cex, "checks": ["checks/C43_unnormalized_omega.py"],
        "passes": {
            "restate": "f:S->R (genus g) nonconstant holomorphic, distinct a_1..a_q: (q-2+2g)T_{f,omega}+T(r,R) <= "
                       "sum Nbar + O(log T + log||S||sup + log gamma + delta log r) off E_delta.",
            "attack": "Scaling omega breaks it (e^z, c=2,10 verified numerically). With int omega=1 no "
                      "counterexample; matches the classical Nevanlinna/Chern SMT.",
            "proof_steps": "g=0 reduction GAP (C44); (16) OK (C45); Gauss-Bonnet display WRONG step (C46, "
                           "sign-changing K'); (17) WRONG direction + N->Nbar switch (C47); (18) OK modulo Lemma "
                           "3.6; conclusion OK once (17) repaired.",
            "hypothesis_ledger": "int omega=1 used, unstated; gamma>=0 unstated (I3); nonconstancy gives T->inf.",
            "cross_statement": "Theorem 3.4 as printed in Sec. 3 has N_f, not Nbar, while Theorem I and the g=0 "
                               "reduction need the Nbar form (proved in (12))."},
        "alternate_readings": [
            "A: omega implicitly normalised via the cited Chern identity (14) -> theorem holds; omission is a "
            "presentation gap.",
            "B: omega arbitrary as literally stated -> false (counterexample above)."],
        "prover_hint": "refute",
        "prover_note": "Literal statement refuted by scaling omega (e^z on C, omega = 2 omega_FS); true under "
                       "int omega = 1 via dd^c-lemma T_omega = T_FS + O(1).",
        "new_claim_suggested": None}


reviews = [
    mh("C42", Q42, "Theorem II statement (l. 128)"),
    mh("C43", Q43, "Theorem 4.1 statement (l. 736) and set-up (14), l. 628-633"),
    {"claim_id": "C44", "outcome": "PROOF_DEFECT", "error_detected": True, "confidence": 0.7, "severity": "minor",
     "category": "Invalid inference", "defect_location": "proof of Theorem 4.1, g = 0 reduction (l. 662)",
     "exact_quote": Q44,
     "evidence": (
         "Pointwise comparability $C_1\\omega_{FS}\\le\\omega\\le C_2\\omega_{FS}$ only yields "
         "$C_1T_{FS}\\le T_{f,\\omega}\\le C_2T_{FS}+O(1)$. Theorem 3.4 bounds $(q-2)T_{FS}$; to obtain "
         "$(q-2)T_{f,\\omega}\\le\\dots$ one needs $T_{f,\\omega}\\le T_{FS}+O(\\log T)$, which comparability does not "
         "give when $C_2>1$. Correct route: if $\\int\\omega=1$ then $\\omega-\\omega_{FS}=dd^c\\psi$, $\\psi$ smooth, "
         "so $T_{f,\\omega}=T_{FS}+O(1)$ by Dynkin. Without $\\int\\omega=1$ the reduction and the claim fail (C43 "
         "witness, c=2). Also Theorem 3.4 as printed has $N_f$, not $\\bar N_f$, and $a_j\\in\\mathbb C$; one must use "
         "the $\\bar N$ form (12)-(13) and move points off $\\infty$ by a Mobius map. Repairable."),
     "missing_hypothesis": "int omega = 1", "stated_elsewhere": None, "counterexample": None,
     "checks": ["checks/C43_unnormalized_omega.py"],
     "passes": {"restate": "If g=0, Thm 4.1 follows from Thm 3.4 since omega is comparable to omega_FS.",
                "attack": "Comparability constants C1<1<C2 cannot be absorbed in O(log T).",
                "proof_steps": "comparability => T_omega = T_FS + O(1): WRONG; true via dd^c-lemma under "
                               "normalisation.",
                "hypothesis_ledger": "needs int omega = 1 (unstated).",
                "cross_statement": "Thm 3.4 states N, not Nbar."},
     "alternate_readings": [], "prover_hint": "prove",
     "prover_note": "Under int omega=1: omega - omega_FS = dd^c psi gives T_omega = T_FS + O(1); then (12)+(13).",
     "new_claim_suggested": None},
    {"claim_id": "C45", "outcome": "NO_DEFECT_FOUND", "error_detected": False, "confidence": 0.8, "severity": None,
     "category": None, "defect_location": None, "exact_quote": None,
     "evidence": (
         "Recomputed: $f^*\\Phi$ has local density $C\\,w(f)|f'|^2\\prod u_{a_j}^2(f)/\\prod\\log^2u_{a_j}^2(f)$. "
         "$dd^c\\log w(f)=-f^*\\mathrm{Ric}(\\omega)=-f^*(K'\\omega)$; $dd^c\\log|f'|^2=D_{f,ram}$; "
         "$dd^c\\log u_{a_j}^2(f)=f^*\\omega-(f-a_j)_0$ by (14); $-dd^c\\log h=\\mathscr R$; the log-log factor gives "
         "$-2\\sum dd^c\\log\\log u^2_{a_j}(f)$. Sum = (16). Check: $\\omega=\\omega_{FS}$, $K'\\omega=2\\omega_{FS}$ "
         "recovers (10). Needs $u_a>1$ (rescale $u_a$; harmless) and (15) ($\\mathrm{Ric}\\,\\omega=K'\\omega$), which is "
         "referenced but absent from the manuscript text; standard."),
     "missing_hypothesis": None, "stated_elsewhere": None, "counterexample": None, "checks": [],
     "passes": {"restate": "Current identity (16).", "attack": "Curvature-term sign checked against (10).",
                "proof_steps": "all OK", "hypothesis_ledger": "(14) presupposes int omega = 1 (see C43).",
                "cross_statement": "(15) referenced but missing from text."},
     "alternate_readings": [], "prover_hint": "prove",
     "prover_note": "Direct dd^c log computation of the pulled-back density.", "new_claim_suggested": None},
    {"claim_id": "C46", "outcome": "PROOF_DEFECT", "error_detected": True, "confidence": 0.8, "severity": "minor",
     "category": "Invalid inference",
     "defect_location": "proof of Theorem 4.1, Gauss-Bonnet display, fourth line (l. 709)", "exact_quote": Q46,
     "evidence": (
         "The step multiplies the FMT bound $N_f(r,\\zeta)\\le T_{f,\\omega}(r)+O(1)$ by $K'(\\zeta)$ and integrates "
         "keeping '$\\ge$'. Valid only where $K'\\le0$. Nothing makes $K'\\le0$: $\\omega$ is an arbitrary positive form, "
         "and for $g=1$ Gauss-Bonnet gives $\\int K'\\omega=0$, so every non-flat $\\omega$ has $K'>0$ on an open set, "
         "where the pointwise inequality reverses. So the displayed '$\\ge$' does not follow. The conclusion is still "
         "true, with equality up to O(1): if $\\int\\omega=1$, $K'\\omega-(2-2g)\\omega=dd^c\\psi$ with $\\psi$ smooth, "
         "hence $\\int_{r_0}^r\\frac{dt}{t}\\int_{D(t)}f^*(K'\\omega)=(2-2g)T_{f,\\omega}(r)+O(1)$ by Dynkin. "
         "(Typo: $D^{\\mathscr S}(r)$ in line 1 should be $D^{\\mathscr S}(t)$.)"),
     "missing_hypothesis": None, "stated_elsewhere": None,
     "counterexample": "g=1, non-flat omega (e.g. density 1 + eps cos(2 pi x) on a square torus): K' takes both "
                       "signs, so N K' >= (T+O(1)) K' fails pointwise where K'>0 and N < T.",
     "checks": [],
     "passes": {"restate": "int int f*(K'omega) >= (2-2g)T + O(1).", "attack": "Sign of K' uncontrolled.",
                "proof_steps": "change of variables OK; Fubini OK; multiply by K' WRONG (needs K'<=0); "
                               "Gauss-Bonnet OK given int omega = 1.",
                "hypothesis_ledger": "K'<=0 used, not assumed; int omega = 1 needed.",
                "cross_statement": "C47 needs the opposite (upper) bound."},
     "alternate_readings": [], "prover_hint": "prove",
     "prover_note": "Conclusion true (equality up to O(1)) via K'omega = (2-2g)omega + dd^c psi; printed pointwise "
                    "route invalid.", "new_claim_suggested": None},
    {"claim_id": "C47", "outcome": "PROOF_DEFECT", "error_detected": True, "confidence": 0.78, "severity": "minor",
     "category": "Invalid inference", "defect_location": "proof of Theorem 4.1, derivation of (17) (l. 686-722)",
     "exact_quote": Q47,
     "evidence": (
         "The preceding display has $-\\int_{r_0}^r\\frac{dt}{t}\\int_{D(t)}f^*(K'\\omega)$ on the right of '$\\ge$'. "
         "Bounding it below by $-(2-2g)T$ needs the UPPER bound $\\int\\!\\int f^*(K'\\omega)\\le(2-2g)T+O(1)$, but the "
         "Gauss-Bonnet display (C46) supplies only a LOWER bound, which gives $-\\int\\!\\int\\le-(2-2g)T$: wrong "
         "direction. Second, the preceding display has $-\\sum N_f(r,a_j)$ after dropping $N(r,D_{f,ram})$; since "
         "$N\\ge\\bar N$, replacing $-N$ by $-\\bar N$ in (17) enlarges the right side and does not follow (needs "
         "$N(r,D_{f,ram})\\ge\\sum(N-\\bar N)$ retained, as done in Sec. 3). Both repairable: the dd^c-lemma gives the "
         "curvature term with equality up to O(1), and keeping $D_{ram}$ restores $\\bar N$. (17) is true under "
         "$\\int\\omega=1$ but not derived as written."),
     "missing_hypothesis": None, "stated_elsewhere": None, "counterexample": None, "checks": [],
     "passes": {"restate": "(17) lower bound for (1/2) int log xi.", "attack": "Direction check of chained inequalities.",
                "proof_steps": "Dynkin on (16) OK; dropping D_ram OK; using C46 WRONG direction; N->Nbar WRONG as "
                               "written; log-log term OK.",
                "hypothesis_ledger": "int omega = 1.", "cross_statement": "C46 gives >=, (17) needs <=."},
     "alternate_readings": [], "prover_hint": "prove",
     "prover_note": "Use int int f*(K'omega) = (2-2g)T + O(1) (dd^c-lemma) and keep N(r,D_ram) >= sum(N - Nbar).",
     "new_claim_suggested": None},
]
json.dump({"reviews": reviews}, open(os.path.join(D, 'audit', 'adversary_b7.json'), 'w', encoding='utf8'),
          ensure_ascii=False, indent=1)
print("ok", len(reviews))
