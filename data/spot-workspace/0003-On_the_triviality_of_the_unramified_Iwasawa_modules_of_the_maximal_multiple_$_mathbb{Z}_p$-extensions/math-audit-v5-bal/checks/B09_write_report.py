import json, os
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
idout = """C66 |K|-8(a+b)(a^2-ab+b^2): 0
C65 literal |K|-8(a+b)(a-ab+b^2): 8*a*(a - 1)*(a + b)
witness p=5 a=2 b=0 c=b-a: |K| mod p= 4  8(a+b)(a-ab+b^2) mod p= 2  a^2+bc mod p= 4  a-ab+b^2 mod p= 2"""
R = []
R.append({"claim_id": "C62", "outcome": "PROOF_DEFECT", "error_detected": True, "confidence": 0.75, "severity": "critical",
 "category": "Invalid inference", "defect_location": "proof of Proposition 4.2.1, §4.2.3, final paragraph (l. 1081-1093)",
 "exact_quote": r"we can take a \( \operatorname{Gal}(N/k_{\text{cyc}}) \)-subgroup \( H \) in \( \operatorname{Gal}(C/N) \) such that \( \operatorname{Gal}(C/N) \simeq H \times X(\tilde{k})_{\operatorname{Gal}(\tilde{k}/k)} \) as a \( \operatorname{Gal}(N/k_{\text{cyc}}) \)-module",
 "evidence": ("Let $W=\\mathrm{Gal}(C/N)$, $X=X(\\tilde k)_{\\mathrm{Gal}(\\tilde k/k)}\\subset W$ (trivial action), $\\tau$ a generator of $\\mathrm{Gal}(N/k_{cyc})$. "
  "Since $\\tilde k/k_{cyc}$ is abelian, $\\tau$ acts trivially on $W/X=\\mathrm{Gal}(\\tilde k/N)\\cong\\mathbb Z_p^2$, so $(\\tau-1)W\\subset X$ and $(\\tau-1)X=0$. "
  "If $H$ is a $\\tau$-stable complement ($H\\cap X=0$), then $(\\tau-1)H\\subset H\\cap X=0$, so $\\tau$ acts trivially on $W=H\\oplus X$. Hence the asserted splitting exists **iff** $\\tau$ already acts trivially on $W$, "
  "i.e. iff $C/k_{cyc}$ is abelian, which (as $C/k_{cyc}$ is unramified and $L(k_{cyc})=\\tilde k$) is exactly the conclusion $C=\\tilde k$. "
  "'Adding a linear form of $g_1,\\dots,g_{m-2}$ to $g_{m-1},g_m$' cannot help: for $h=g_{m-1}+w$, $w\\in X$, $\\tau h-h=\\tau g_{m-1}-g_{m-1}$ is unchanged. "
  "Mod-$p$ model (checks/C62_splitting.py): $W=\\mathbb F_3^3$, $X=\\langle e_1\\rangle$, $\\tau e_2=e_2+e_1$: `2-dim subspaces: 13  complements of X: 9  tau-stable complements: 0`. "
  "Without the splitting the argument only yields $X\\subset(\\tau-1)W$ (the maximal abelian subextension of $C/k_{cyc}$ lies in $\\tilde k$), which is automatic, so no contradiction is reached. "
  "Contrast §3.1.3 (l. 531), where $k\\subset k_{cyc}\\subset N_pN_{\\bar p}$ with $N_p\\cap N_{\\bar p}=k$ lets Lemma 2.1.2 conclude directly; here $N^{(2)}\\cap\\overline N^{(2)}\\leftrightarrow D_3\\overline D_3=\\langle\\gamma x^{-b}y^{-c},x^{a+b-c}y^{a+b+c},z\\rangle$ is a $\\mathbb Z_p$-extension of $k$ not inside $k_{cyc}$, so that route is unavailable and the splitting is load-bearing. "
  "Rest of the proof: Lemma 4.2.2(i),(ii) correct (C65-C67; (ii) is vacuous since $S_1-S_2=(a+b)(a-b+c)$); Lemmas 4.2.3, 4.2.5, Cor 4.2.6 OK modulo typos (l. 1002 'above p_3' should be p_1; Gal(L_1/k^{(1)}) should be Gal(L_1/k^{(2)})); Lemmas 4.2.7, 4.2.9 have omitted proofs (GAP)."),
 "missing_hypothesis": None, "stated_elsewhere": None,
 "counterexample": "Module level: W=Z_p^3 (or F_3^3), X=<g1> with trivial action, tau(g2)=g2+g1, tau(g3)=g3; tau is trivial on W/X but X has no tau-stable complement.",
 "checks": ["checks/C62_splitting.py", "checks/B09_identities.py"],
 "passes": {"restate": "Degree-6 CM k with (I)-(III), dim A(k)/p<=1, a+b unit mod p => X(k~)=0.",
  "attack": "No arithmetic counterexample constructible (needs class-field data); attacked the proof.",
  "proof_steps": "4.2.2(i) OK (typo a->a^2); 4.2.2(ii) OK, vacuous; 4.2.3(i)(ii)(iii) OK; 4.2.5 OK (Gal(k1 k1bar/k_cyc) procyclic, so Lemma 2.1.2 applies); 4.2.6 OK (typos); 4.2.7 GAP (omitted); 4.2.8 OK modulo 4.2.7 (Gal(N Nbar/k_cyc) rank 1); 4.2.9 GAP (omitted); C/N abelian OK; tau-stable splitting WRONG; conclusion collapses.",
  "hypothesis_ledger": "a+b unit used (Lemma 4.2.2, saturation of N^(1), N); dim<=1 used in 4.2.2(i); L(k_cyc)=k~ used in 4.2.5, 4.2.8 and the final step; A(k)=D(k) via Lemma 4.1.4.",
  "cross_statement": "The fact 'k~ = max abelian p-ext unramified outside p' (l. 950) is true: inertia at each split prime is a quotient of U_v^1=Z_p surjecting onto Gal(k_cyc/k)=Z_p, so M/k_cyc is unramified and M is in L(k_cyc)=k~."},
 "alternate_readings": ["Row vs column convention for the displayed matrix: under either, tau is unipotent with (tau-1)W in X, and a tau-stable complement forces tau=1; the defect survives both readings."],
 "prover_hint": "unclear", "prover_note": "Not formalisable; the final splitting step must be replaced (e.g. show directly that the commutator pairing Gal(N/k_cyc) x Gal(k~/N) -> X_G vanishes).",
 "new_claim_suggested": "§4.2.3 (l. 1093): existence of a Gal(N/k_cyc)-stable complement H of X(k~)_{Gal(k~/k)} in Gal(C/N); false as a module-theoretic inference unless the action is already trivial."})
R.append({"claim_id": "C65", "outcome": "COUNTEREXAMPLE", "error_detected": True, "confidence": 0.6, "severity": "minor",
 "category": "Algebraic manipulation", "defect_location": "proof of Lemma 4.2.2(i), l. 881 and l. 883",
 "exact_quote": r"we obtain \( |K| \equiv 8(a + b)(a - ab + b^2) \)",
 "evidence": "Literal formula is false; intended $a^2-ab+b^2$. Script output:\n```\n" + idout + "\n```\nWith $c=b-a$: $(a+b)^2+3c^2=4(a^2-ab+b^2)$ and $a^2+bc=b^2-ac=c^2+ab=a^2-ab+b^2$. The printed $a-ab+b^2$ differs by $a^2-a$. The slip is repeated consistently (l. 881, 883) and does not affect the argument under the evident reading (C66). Typographical; reported only because C65 is the as-printed claim.",
 "missing_hypothesis": None, "stated_elsewhere": None,
 "counterexample": "p=5, a=2, b=0, c=b-a=3: |K|=4 mod 5 but 8(a+b)(a-ab+b^2)=2 mod 5; a^2+bc=4 but a-ab+b^2=2.",
 "checks": ["checks/B09_identities.py"],
 "passes": {"restate": "For c=b-a in Z/p: |K| = 8(a+b)(a-ab+b^2) and each minor = a-ab+b^2 (literal).", "attack": "Fails at p=5, (a,b)=(2,0).", "proof_steps": "Substitution WRONG only by the a vs a^2 typo.", "hypothesis_ledger": "p odd only.", "cross_statement": "C66 (intended reading) holds."},
 "alternate_readings": ["Literal 'a - ab + b^2': false.", "Intended 'a^2 - ab + b^2': true (C66)."],
 "prover_hint": "refute", "prover_note": "Witness p=5, a=2, b=0, c=3 (=b-a mod 5): LHS 4, RHS 2 in ZMod 5.", "new_claim_suggested": None})
R.append({"claim_id": "C66", "outcome": "NO_DEFECT_FOUND", "error_detected": False, "confidence": 0.93, "severity": None, "category": None,
 "defect_location": None, "exact_quote": None,
 "evidence": "Sympy: $|K|(c=b-a)-8(a+b)(a^2-ab+b^2)=0$; all three minors equal $a^2-ab+b^2$ at $c=b-a$. Exhaustive check p=3,5,7,11 over a-b+c=0, a+b!=0, not in case (iii) of Cor 4.1.6: 0 failures of |K|!=0. If $a^2-ab+b^2\\equiv0$ all minors vanish, so dim A/p<=1 forces a=b=c=0 mod p, contradicting a+b!=0. Factor 8 is a unit since p is odd.",
 "missing_hypothesis": None, "stated_elsewhere": None, "counterexample": None, "checks": ["checks/B09_identities.py"],
 "passes": {"restate": "p odd, a-b+c=0, a+b!=0, not(all minors 0 with (a,b,c)!=0) => |K|!=0 mod p.", "attack": "Exhaustive small p: none.", "proof_steps": "substitution OK; use of Cor 4.1.6(iii) OK.", "hypothesis_ledger": "a+b!=0 used for the factor (a+b); dim<=1 used via 4.1.6(iii).", "cross_statement": "Cor 4.1.6 determinant identity verified: det A=(a-b+c)S."},
 "alternate_readings": [], "prover_hint": "prove", "prover_note": "subst c=b-a in ZMod p, linear_combination; nonvanishing by case split on a^2-ab+b^2=0.", "new_claim_suggested": None})
R.append({"claim_id": "C67", "outcome": "NO_DEFECT_FOUND", "error_detected": False, "confidence": 0.92, "severity": None, "category": None,
 "defect_location": None, "exact_quote": None,
 "evidence": "Polynomial identity $|K|=2(a+b)c(a-b+c)+2(a+b)(S_1+S_2)$ with $S_1=(a^2+bc)+(c^2+ab)$, $S_2=(b^2-ac)+(c^2+ab)$ (sympy: 0), so under $S_1\\equiv S_2\\equiv0$, $|K|\\equiv2(a+b)c(a-b+c)$; at c=0, $|K|=2(a+b)^3$. Note $S_1-S_2=(a+b)(a-b+c)$, so e=0, a+b!=0, S1=S2=0 are jointly inconsistent mod p: exhaustive p=3..13 found 0 instances. Lemma 4.2.2(ii) is therefore vacuously true. 'in the case c ≡ 0' at l. 888 is a typo for c not 0.",
 "missing_hypothesis": None, "stated_elsewhere": None, "counterexample": None, "checks": ["checks/B09_identities.py"],
 "passes": {"restate": "S1=S2=0 mod p => |K|=2(a+b)c(a-b+c); c=0 => |K|=2(a+b)^3.", "attack": "No counterexample; hypotheses vacuous given a+b, a-b+c units.", "proof_steps": "substitution OK; typo c≡0.", "hypothesis_ledger": "a-b+c!=0, a+b!=0 used.", "cross_statement": "Second line of (4.2) is automatic."},
 "alternate_readings": [], "prover_hint": "prove", "prover_note": "linear_combination 2*(a+b)*(h1+h2); or derive contradiction from S1-S2=(a+b)(a-b+c).", "new_claim_suggested": None})
R.append({"claim_id": "C68", "outcome": "NO_DEFECT_FOUND", "error_detected": False, "confidence": 0.86, "severity": None, "category": None,
 "defect_location": None, "exact_quote": None,
 "evidence": "(i) In basis (xy, xz^{-1}), I2, I3 have coordinates (a-c,-(a+b)), (a+b,-(b+c)); det = S=(a^2+bc)+(b^2-ac)+(c^2+ab) (sympy 0), so index p^f (S!=0 as A(k) is finite). (ii) Each D_i adds one of x,y,z, giving the whole group (one prime, inert); I_i lies in <I1,I2,I3> inside <γ,xy,xz^{-1}> (unramified); for barred inertia the functional φ=u1-u2+u3, which vanishes on <xy,xz^{-1}>, gives φ(Ī_i)=a-b+c for i=1,2,3, so Ī_i is totally ramified when a-b+c is a unit. Display l. 946 writes I_i where Ī_i is meant (bars lost); notational.",
 "missing_hypothesis": None, "stated_elsewhere": None, "counterexample": None, "checks": ["checks/B09_identities.py"],
 "passes": {"restate": "k^(1) in L0 with index p^f; p_i inert, p̄_i totally ramified in k^(1)/k.", "attack": "none", "proof_steps": "all OK", "hypothesis_ledger": "a+b unit (quotient generated by xy), a-b+c unit (4.2), S!=0.", "cross_statement": "consistent with the Lemma 4.1.4 table."},
 "alternate_readings": [], "prover_hint": "prove", "prover_note": "Lattice identities (C69) plus 2x2 determinant = S.", "new_claim_suggested": None})
R.append({"claim_id": "C69", "outcome": "NO_DEFECT_FOUND", "error_detected": False, "confidence": 0.97, "severity": None, "category": None,
 "defect_location": None, "exact_quote": None,
 "evidence": "Sympy: all four vector identities (l. 926, 930, 933, 937) reduce to zero vectors.", "missing_hypothesis": None, "stated_elsewhere": None, "counterexample": None,
 "checks": ["checks/B09_identities.py"],
 "passes": {"restate": "Additive identities in Z_p^3.", "attack": "symbolic check", "proof_steps": "OK", "hypothesis_ledger": "none", "cross_statement": "none"},
 "alternate_readings": [], "prover_hint": "prove", "prover_note": "funext over Fin 3 / Fin 4, then ring.", "new_claim_suggested": None})
R.append({"claim_id": "C70", "outcome": "NO_DEFECT_FOUND", "error_detected": False, "confidence": 0.82, "severity": None, "category": None,
 "defect_location": None, "exact_quote": None,
 "evidence": "The unproved premise at l. 950, 'k~ = maximal abelian p-ext unramified outside p', holds: p splits completely, U_v^1≅Z_p, and inertia in Gal(M/k) is a quotient of Z_p surjecting onto Gal(k_cyc/k)≅Z_p, hence injects; so M/k_cyc is unramified abelian and M lies in L(k_cyc)=k~. Then L0 is in L(k^(1)) by 4.2.3(ii); p1 is totally ramified in k^(2)/L0 since Gal(k^(2)/L0)=<I1,I2,I3>/<I2,I3> is generated by γ and γ is not in <I2,I3>. L0' (max abelian-over-k subfield of L(k^(1))) is in fact unramified at p1,p2,p3 over k, so a fortiori contained in k^(2). Argument OK.",
 "missing_hypothesis": None, "stated_elsewhere": "L(k_cyc)=k~ is condition (III)/(iv), l. 230, 244", "counterexample": None, "checks": [],
 "passes": {"restate": "L0 = L(k^(1)) ∩ k^(2) = max abelian-over-k subextension of L(k^(1)).", "attack": "none", "proof_steps": "premise GAP (fillable, above); rest OK", "hypothesis_ledger": "(4.2) used via 4.2.3(ii).", "cross_statement": "consistent"},
 "alternate_readings": [], "prover_hint": "unclear", "prover_note": "Not formalisable in Mathlib; informal argument sound.", "new_claim_suggested": None})
R.append({"claim_id": "C71", "outcome": "NO_DEFECT_FOUND", "error_detected": False, "confidence": 0.75, "severity": None, "category": None,
 "defect_location": None, "exact_quote": None,
 "evidence": "Key checks: (1) L(k^(1)) ∩ k~ = L0, so Gal(L(k^(1))/L0) ≅ Y. (2) The HS surjection ∧²X(k_cyc) ↠ X(k~)_{Gal(k~/k_cyc)} is valid: the max abelian subextension of L(k~)/k_cyc is unramified over k_cyc (k~/k_cyc unramified), hence equals k~; J=-1 on X(k_cyc) gives trivial J on ∧², so M1=M̄1. (3) k^(1)∩k̄^(1)=k: H1=<γ,xy,xz^{-1}>, and J(H1) adds x^{a-b+c} (functional φ). (4) H1∩J(H1)=<xy,xz^{-1}> lies in <x,y,z>, so k_cyc is in k^(1)k̄^(1) and Gal(k^(1)k̄^(1)/k_cyc)≅Z_p via φ is procyclic, so Lemma 2.1.2 (which needs a Z_p-cyclic quotient) applies and M1/k_cyc is abelian. (5) Nakayama on Y. The OCR has lost bars (l. 966 definition of M̄1, l. 997 k^(1)k^(1)); forward reference to k^(3) ↔ I3. No defect.",
 "missing_hypothesis": None, "stated_elsewhere": None, "counterexample": None, "checks": ["checks/B09_identities.py"],
 "passes": {"restate": "L(k^(1)) = L0, i.e. L(k^(1)) is abelian over k.", "attack": "Checked the procyclicity hypothesis of Lemma 2.1.2: satisfied (rank 1).", "proof_steps": "all OK; bars garbled", "hypothesis_ledger": "a-b+c unit used for k1∩k̄1=k and k_cyc in k1k̄1; L(k_cyc)=k~ used twice; J=-1 on X(k_cyc).", "cross_statement": "consistent with 4.2.3(iii)"},
 "alternate_readings": [], "prover_hint": "unclear", "prover_note": "Not formalisable; the rank-1 computation for Gal(k1 k1bar/k_cyc) is a checkable lattice fact.", "new_claim_suggested": None})
paper = json.load(open(os.path.join(A, "audit", "run.json"), encoding="utf8"))["paper_path"]
txt = open(paper, encoding="utf8").read()
for r in R:
    if r["exact_quote"]:
        assert r["exact_quote"] in txt, r["claim_id"]
json.dump({"reviews": R}, open(os.path.join(A, "audit", "adversary_B09.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
print("ok", len(R))
