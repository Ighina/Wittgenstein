import json, os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "audit", "adversary_D.json")


def R(cid, conf, ev, passes, hint, note, checks=None, alt=None):
    return {"claim_id": cid, "outcome": "NO_DEFECT_FOUND", "error_detected": False,
            "confidence": conf, "severity": None, "category": None,
            "defect_location": None, "exact_quote": None, "evidence": ev,
            "missing_hypothesis": None, "stated_elsewhere": None, "counterexample": None,
            "checks": checks or [], "passes": passes, "alternate_readings": alt or [],
            "prover_hint": hint, "prover_note": note, "new_claim_suggested": None}


rv = []
rv.append(R("C19", 0.92,
 "Re-derived from Bochner: $f(x)=\\int_\\Gamma\\gamma(x)d\\mu$, $\\mu(\\Gamma)=f(0)$. With $V$ symmetric, $f*\\chi(x)=\\int\\gamma(x)\\psi(\\gamma)d\\mu$, $\\psi(\\gamma)=\\lambda(V)^{-1}\\int_V\\mathrm{Re}\\,\\gamma\\in[-1,1]$. Cauchy-Schwarz: $|f-f*\\chi|^2\\le f(0)\\int(1-\\psi)^2d\\mu\\le 2f(0)\\int(1-\\psi)d\\mu=2f(0)\\lambda(V)^{-1}\\int_V(f(0)-\\mathrm{Re} f)$. Constant $2f(0)$ correct. Script: on $\\mathbb Z_N$ (3000 random complex PD $f$, random symmetric $V$) `max(lhs-rhs) = 0.0` (equality only for $V=\\{0\\}$); on $\\mathbb R$ Gaussian/cos/mixture: `max(lhs-rhs) = -0.0033, -0.0033, -0.0136`.",
 {"restate": "f continuous PD on LCA G, V symmetric nbhd of 0 with compact closure (0<λ(V)<∞), χ=1_V/λ(V): ∀x, |f(x)-f*χ(x)|² ≤ 2f(0)λ(V)^{-1}∫_V(f(0)-Re f).",
  "attack": "Z_N random PD f and R examples; no violation.",
  "proof_steps": "Cited [17, Thm 1.4.3]; re-derivation via Bochner + Cauchy-Schwarz + (1-t)²≤2(1-t) for t∈[-1,1]: OK.",
  "hypothesis_ledger": "symmetry of V makes ψ real; compact closure gives λ(V)<∞; nbhd gives λ(V)>0; measurability of V implicit (may take V open).",
  "cross_statement": "Used in Theorem 6 with V chosen from continuity of f; consistent."},
 "prove", "Bochner representation + Cauchy-Schwarz + (1-ψ)²≤2(1-ψ); Bochner on LCA groups is not in Mathlib.",
 ["checks/C19_lemma4_bound.py"]))
rv.append(R("C20", 0.9,
 "Standard proof. $L_n(h)=\\int h(g)\\varphi_n(-g)dg$ is the $L^2$ pairing of $\\varphi_n$ with $\\overline{h(-\\cdot)}$, so weak convergence ⇔ $L_n\\to L$ pointwise; $|L_n(h)|\\le C\\|h\\|_2$ gives equicontinuity directly (the UBP invocation is superfluous, not wrong). Pointwise + equicontinuous ⇒ uniform on norm-compact sets (finite ε-net). $x\\mapsto{}_xk$ is continuous into $L^2$, so $\\{{}_xk:x\\in K\\}$ is compact. Identity $k*\\varphi_n(x)=L_n({}_xk)$ checked (C21). The bound $\\|\\varphi_n\\|\\le C$ is redundant (weakly convergent sequences are bounded).",
 {"restate": "k∈L²(G), φ_n⇀φ weakly in L²(G), sup‖φ_n‖₂≤C ⇒ sup_{x∈K}|k*φ_n(x)-k*φ(x)|→0 for each compact K.",
  "attack": "ε-net argument robust; complex vs real pairing handled by the reflection/conjugation bijection of L².",
  "proof_steps": "L,L_n continuous OK | Hölder bound OK | UBP→equicontinuity OK (overkill) | weak⇔pointwise OK | equicont+pointwise⇒uniform on compacts OK | translation continuity OK | identity OK",
  "hypothesis_ledger": "k∈L² used for translates in L²; C for equicontinuity; Haar invariance in the substitution.",
  "cross_statement": "Applied in Theorem 6 with k=χ∈L² and φ_n=f_n; needs χ*f_n=f_n*χ, true on abelian (unimodular) groups."},
 "unclear", "True and standard; Lean needs Lp translation continuity and the weak topology on L² — heavy.",
 ["checks/C21_conv_identity.py"]))
rv.append(R("C21", 0.97,
 "Substitute $y=x+g$ (translation invariance): $\\int k(y)\\varphi(x-y)dy=\\int k(x+g)\\varphi(-g)dg$. Exact check on $\\mathbb Z_N$, $N=1..24$, random integer data: `mismatches: 0`.",
 {"restate": "For translation-invariant λ on abelian G: ∫k(y)φ(x−y)dλ(y)=∫k(x+g)φ(−g)dλ(g) for all x.",
  "attack": "Exact integer check on Z_N; sign of substitution correct.",
  "proof_steps": "single change of variables y=x+g: OK",
  "hypothesis_ledger": "only left-invariance of λ.",
  "cross_statement": "Matches convolution definition l. 55 and translate convention ₓk(g)=k(x+g)."},
 "prove", "integral_add_left_eq_self (MeasurePreserving (x + ·)); one rewrite.",
 ["checks/C21_conv_identity.py"]))
rv.append(R("C22", 0.88,
 "Triangle inequality OK; choose $V$ symmetric with compact closure and Lemma-4 bound $b<\\varepsilon^2/9$ by continuity of $f$ at 0, so $\\|f*\\chi-f\\|_\\infty\\le\\sqrt b<\\varepsilon/3$; with $V$ fixed, $\\int_V f_n\\to\\int_V f$ (test against $1_V\\in L^2$) and $f_n(0)\\to f(0)$, so the $f_n$-bound eventually $<\\varepsilon^2/9$ (C23); Lemma 5 with $k=\\chi$ (weakly convergent ⇒ bounded) gives the middle term. Quantifier order correct: $V$ depends only on $\\varepsilon,f$; $N,M$ chosen after $V$ — this resolves the uniformity-in-$n$ lead. Also consistent with Rudin 1.5.2 (bounded sup norms since $|f_n|\\le f_n(0)$, plus weak $L^2$ ⇒ weak* against $L^1$).",
 {"restate": "f_n,f ∈ P(G)∩L²(G), f_n⇀f weakly in L², f_n(0)→f(0) ⇒ f_n→f uniformly on compacts.",
  "attack": "Mass escape impossible as |f_n|≤f_n(0); no counterexample; reduces to Rudin 1.5.2.",
  "proof_steps": "triangle OK | V choice OK | Lemma4 on f OK | N via C23 OK | Lemma4 on f_n OK | M via Lemma 5 OK | conclusion OK",
  "hypothesis_ledger": "weak L² conv used for ∫_V f_n and Lemma 5; f_n(0)→f(0) in C23; continuity of f for V; PD in Lemma 4. f_n,f∈L² implicit in hypothesis.",
  "cross_statement": "Lemma 4 hypotheses met (V symmetric, compact closure); Lemma 5 hypotheses met (χ∈L², bounded sequence)."},
 "unclear", "Sound ε/3 argument; if formalised take Lemma 4 (Bochner) and Lemma 5 as hypotheses.", []))
rv.append(R("C23", 0.92,
 "For fixed $V$, $\\lambda(V)<\\infty$ so $1_V\\in L^2$ and $\\int_V f_n\\to\\int_V f$; with real parts and $f_n(0)\\to f(0)$ the expression $2f_n(0)\\lambda(V)^{-1}(\\lambda(V)f_n(0)-\\int_V\\mathrm{Re}f_n)$ converges to the $f$-expression $<\\varepsilon^2/9$; strict inequality persists eventually.",
 {"restate": "a_n:=2f_n(0)λ(V)^{-1}∫_V(f_n(0)-Re f_n) → a (same for f), a<ε²/9 ⇒ ∃N ∀n>N a_n<ε²/9.",
  "attack": "Limit of products of convergent sequences; no failure.",
  "proof_steps": "weak conv against 1_V OK | product limit OK | eventually strict OK",
  "hypothesis_ledger": "λ(V)<∞, weak L² conv, f_n(0)→f(0).",
  "cross_statement": "V chosen in Theorem 6 before N; consistent."},
 "prove", "Tendsto of a_n via weak convergence tested on the indicator of V, then eventually_lt_of_tendsto_lt.", []))
rv.append(R("C24", 0.93,
 "Standard sequential Mazur lemma (Brezis Cor. 3.8: weak and strong closures of convex sets coincide; Ex. 3.4 gives the tail-hull version). For each $n$, $x\\in\\overline{\\mathrm{conv}}^w\\{x_i:i\\ge n\\}=\\overline{\\mathrm{conv}}\\{x_i:i\\ge n\\}$; pick $y_n$ in the hull within $1/n$ of $x$. Correct as stated.",
 {"restate": "E Banach, x_n⇀x ⇒ ∃ y_n ∈ conv{x_i : i≥n} (finite convex combinations) with ‖y_n−x‖→0.",
  "attack": "Statement correct; completeness not even needed.",
  "proof_steps": "Cited; Hahn–Banach separation proof: OK",
  "hypothesis_ledger": "Banach (normed suffices).",
  "cross_statement": "Used in Theorem 8 on L²(G); convexity of 𝒢_G(Ω) keeps h_n in the class."},
 "prove", "Hahn–Banach: norm closure of a convex set is weakly closed; choose y_n within 1/n.", []))
rv.append(R("C37", 0.85,
 "At l. 311 the working sequence is the a.e.-convergent subsequence of the Mazur sequence, which converges strongly, hence weakly, in $L^2$ to $f$; correcting $f$ on a null set leaves its $L^2$ class unchanged. Each $f_n$ is a finite convex combination of continuous PD functions, hence continuous PD, with $f_n(0)=1=f(0)$ (shown just before). All hypotheses of Theorem 6 hold, so $f_n\\to f$ uniformly on compacts, and $(f_n)$ is $D_G(\\Omega)$-extremal (subsequence of an extremal sequence). 'Converges weakly' refers to the replaced sequence but is still true since strong ⇒ weak.",
 {"restate": "Final (f_n) ⊂ 𝒢_G(Ω) extremal, f_n→f in L² and a.e., f continuous PD with f(0)=1 ⇒ f_n→f uniformly on compacts.",
  "attack": "Checked that the replacements (weak subsequence → Mazur → a.e. subsequence) preserve class membership, extremality and L² convergence to the same f.",
  "proof_steps": "weak conv OK (strong⇒weak) | f_n(0)=1→f(0)=1 OK | Theorem 6 applies OK",
  "hypothesis_ledger": "Theorem 6 needs f_n,f continuous PD, weak L² conv, f_n(0)→f(0): all present.",
  "cross_statement": "Consistent with C22."},
 "unclear", "Direct application of Theorem 6; formalisation blocked on Theorem 6/Bochner.", []))
json.dump({"reviews": rv}, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok", len(rv))
