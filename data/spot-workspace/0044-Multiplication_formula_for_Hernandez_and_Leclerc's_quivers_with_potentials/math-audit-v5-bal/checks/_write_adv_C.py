import json, os
base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
paper = open(os.path.join(os.path.dirname(base), "paper.md"), encoding="utf-8").read()
Q16 = r"Hence, \(q_\eta^{-1}(T', W') \cong \mathrm{Hom}_A(M_2, M_{1| W/W'})\)."
assert Q16 in paper
chk = ["checks/C13_C16_fibres_F2.py"]
out = ("trials 25; C13 fibre-size mismatches: 0; C15 fibre not empty-or-|Hom_A(T',W/W')|: 0; "
       "C16 literal Hom_A(M2, M2/W') size != fibre size: 145 cases, e.g. W'=0, T'=0: |fibre| = 1, "
       "|Hom(T',W/W')| = 1, |Hom(M2,M2/W')| = 4")


def nd(cid, conf, restate, attack, steps, ledger, cross, hint, note, alt=None, ev=""):
    return {"claim_id": cid, "outcome": "NO_DEFECT_FOUND", "error_detected": False,
            "confidence": conf, "severity": None, "category": None, "defect_location": None,
            "exact_quote": None, "evidence": ev, "missing_hypothesis": None,
            "stated_elsewhere": None, "counterexample": None,
            "checks": chk if cid in ("C13", "C14", "C15") else [],
            "passes": {"restate": restate, "attack": attack, "proof_steps": steps,
                       "hypothesis_ledger": ledger, "cross_statement": cross},
            "alternate_readings": alt or [], "prover_hint": hint, "prover_note": note,
            "new_claim_suggested": None}


R = []
R.append(nd("C13", 0.88,
  "Fix $V=W\\oplus T$ (I-graded). For $W'\\le W$, $T'\\le T$, the set $\\{V'\\le V: V'\\cap W=W',\\ \\pi_T(V')=T'\\}$ is in bijection with $\\mathrm{Hom}_I(T',W/W')$ via $z\\mapsto V_z=(W',0)+\\{(\\tilde z(t),t)\\}$ ($\\tilde z$ any lift; independent of the lift since $W'\\subseteq V_z$).",
  "Brute force over $\\mathbb F_2$, $\\dim W=\\dim T=2$, all $(W',T')$: fibre size always $2^{\\dim T'(\\dim W-\\dim W')}=|\\mathrm{Hom}(T',W/W')|$. Output: " + out,
  "Graph construction OK; converse (SES $0\\to W'\\to V'\\to T'\\to0$ gives $z$) OK. Typos only: 'sending $W'$ to $(V'/W\\cap V',\\dots)$' should read $V'$; '$V'/\\ominus W'$' garbled.",
  "Uses only the splitting $V=W\\oplus T$; $T'$ identified with a subspace of $T\\cong V/W$.",
  "Notation clash: $W'$ denotes both a point of $\\mathrm{Gr}_\\beta(m(\\eta))$ (ll. 259-261) and a subspace of $W$; harmless. Component order (quotient first, intersection second) is consistent with the target of $q_\\eta$, $\\mathrm{Gr}(M_1)\\times\\mathrm{Gr}(M_2)$.",
  "prove", "Elementary linear algebra: V' maps to the induced map T' -> W/W'; inverse z -> V_z.",
  ["'$p^{-1}(T',W')=\\mathrm{Hom}_I(T',W/W')$' as a bijection (needs the splitting, which is given) vs a canonical torsor; both fine."],
  "Hint 'lift of z to W needed' refuted: adding $(W',0)$ makes $V_z$ independent of the lift. Hint 'components swapped' refuted: $T'\\subseteq T$, $W'\\subseteq W$, consistent. " + out))
R.append(nd("C14", 0.88,
  "For $W'\\le W$ $x_2$-stable, $T'\\le T$ $x_1$-stable, $z\\in\\mathrm{Hom}_I(T',W/W')$: $x_h(V_z)\\subseteq V_z$ for all $h$ iff $\\bar x_{2,h}z(t)-z(x_{1,h}t)+\\bar u_h(t)=0$ in $W/W'$ for all $t\\in T'$ and all $h$.",
  "Without the submodule hypotheses, (3.7) is not even defined ($z(x_{1,h}t)$ needs $x_{1,h}t\\in T'$; $x_{2,h}z(t)$ for $z(t)\\in W/W'$ needs $x_{2,h}W'\\subseteq W'$), so the charitable reading supplies them. The context at l. 290 makes $(T',W')$ a point of the target of $q_\\eta$, i.e. in $\\mathrm{Gr}(M_1)\\times\\mathrm{Gr}(M_2)$. The dimension condition $\\beta=\\dim T'+\\dim W'$ is also implicit. F_2 brute force: the stable $V_z$ are counted exactly by the solution coset (see the C15 output).",
  "ll. 300-303: $x(z t,t)=(x_2 z t+u t, x_1 t)$ lies in $V_z$ iff $x_2zt+ut-z(x_1t)\\in W'$: OK (given that $W'$ and $T'$ are stable).",
  "Uses $T'$ $x_1$-stable and $W'$ $x_2$-stable (implicit, but forced by the well-definedness of (3.7)).",
  "Consistent with the C13 definition of $V_z$.",
  "prove", "Componentwise computation of x.(w+zt,t); quantify over all arrows h.",
  ["Literal 'pair of vector spaces' without the submodule condition: (3.7) is ill-defined, so there is no meaningful counterexample; under the submodule reading the claim is true."],
  "Hint 'fails if (T',W') are not submodules' holds only under a reading where (3.7) is ill-typed; the paper's context (l. 290, target of $q_\\eta$) supplies the hypothesis. Note for the formaliser: add $x_2W'\\subseteq W'$ and $x_1T'\\subseteq T'$."))
R.append(nd("C15", 0.9,
  "$q_\\eta^{-1}(T',W')=\\{z: \\Lambda(z)+\\bar u|_{T'}=0\\}$ with $\\Lambda(z)=\\bar x_2 z-z x_1$ linear on $\\mathrm{Hom}_I(T',W/W')$; hence it is empty or $z_0+\\ker\\Lambda\\cong\\mathbb A^{\\dim\\ker\\Lambda}$.",
  "F_2 brute force over 25 random $(x_1,x_2,u)$ and all $(T',W')$: every nonempty fibre has exactly $|\\mathrm{Hom}_A(T',W/W')|$ elements, and fibres over non-submodule pairs are empty. " + out,
  "Solution set of an inhomogeneous linear system is empty or an affine coset: OK.",
  "Needs C13 (fibre parametrised by z) and C14.",
  "Consistent with C38/C19, which use only 'empty or affine'.",
  "prove", "Abstract: the preimage of a point under the affine map z -> Lambda z + c is empty or a coset of ker Lambda.",
  [], out))
R.append({"claim_id": "C16", "outcome": "PROOF_DEFECT", "error_detected": True, "confidence": 0.75,
  "severity": "minor", "category": "Invalid inference",
  "defect_location": "proof of Lemma 3.1, ll. 313-319",
  "exact_quote": Q16,
  "evidence": "Differences $z_1-z_2$ of solutions are maps $T'\\to W/W'$ (domain a submodule of $M_1$, codomain a quotient of $M_2$) satisfying $\\bar x_2(z_1-z_2)=(z_1-z_2)x_1$ (l. 310), i.e. elements of $\\mathrm{Hom}_A(T',M_2/W')$. The paper writes $\\mathrm{Hom}_A(M_2,M_{1|W/W'})$. Its domain is $M_2$, the whole module on the wrong side. Its codomain, '$M_1$ restricted to $W/W'$', is meaningless, since $W/W'$ carries $M_2$ (compare the paper's own notation $M_2|_{W'}$, l. 379). Concretely: $T'=0$, $W'=0$ gives the fibre $\\{V'=0\\}$, a single point, while $\\mathrm{Hom}_A(M_2,\\cdot)$ is nonzero, e.g. $\\mathrm{id}\\in\\mathrm{Hom}_A(M_2,M_2)$. F_2 brute force: " + out + ". The downstream conclusion 'empty or affine space' is unaffected (it only needs the fibre to be a coset of a linear space), so the severity is minor.",
  "missing_hypothesis": None, "stated_elsewhere": None,
  "counterexample": "Any $M_2\\neq0$ with $T'=0$, $W'=0$: $q_\\eta^{-1}(0,0)=\\{0\\}$ is a point, but $\\mathrm{Hom}_A(M_2,M_2/W')\\ni\\mathrm{id}$ is at least 1-dimensional.",
  "checks": chk,
  "passes": {"restate": "Claimed: $z_1-z_2\\in\\mathrm{Hom}_A(M_2,M_{1|W/W'})$ and $q_\\eta^{-1}(T',W')\\cong\\mathrm{Hom}_A(M_2,M_{1|W/W'})$. Correct statement: $\\cong\\mathrm{Hom}_A(T',M_2/W')$ (as varieties, when nonempty).",
    "attack": "The T'=0 instance kills the literal formula; F_2 enumeration finds 145 mismatches against the literal reading and 0 against the corrected one.",
    "proof_steps": "ll. 307-311 OK; ll. 313-316 WRONG (domain/codomain wrong); l. 319 WRONG as stated, true after correction.",
    "hypothesis_ledger": "Needs the fibre nonempty (stated). Needs T', W' to be submodules (implicit).",
    "cross_statement": "Lemma 3.1's 'affine space' (C15) survives; only the identification of the model vector space is wrong."},
  "alternate_readings": ["Charitable typo reading $\\mathrm{Hom}_A(M_{1}|_{T'},M_{2}|_{W/W'})=\\mathrm{Hom}_A(T',W/W')$: true. Literal reading (domain $M_2$): false; the codomain $M_{1|W/W'}$ is ill-typed."],
  "prover_hint": "refute",
  "prover_note": "Refute the literal form with T'=W'=0 (the fibre is a point, while Hom_A(M2,-) contains a nonzero map); prove the corrected form, iso to Hom_A(T',W/W').",
  "new_claim_suggested": None})
R.append(nd("C38", 0.8,
  "For fixed $\\eta$, $q_\\eta:\\mathrm{Gr}_\\beta(m(\\eta))\\to\\bigsqcup\\mathrm{Gr}_{\\alpha_1}(M_1)\\times\\mathrm{Gr}_{\\alpha_2}(M_2)$ is a morphism whose nonempty fibres are affine spaces (C15), so $\\chi(\\mathrm{Gr}_\\beta(m(\\eta)))=\\chi(\\mathrm{Im}\\,q_\\eta)=\\chi(L_1)$.",
  "Check with $m(\\eta)$ split: then $L_1$ is all of $\\bigsqcup\\mathrm{Gr}\\times\\mathrm{Gr}$, giving $F_{M_1\\oplus M_2}=F_{M_1}F_{M_2}$ (l. 221), which is consistent.",
  "Fibration whose fibres have $\\chi=1$, with constructible image: $\\chi(X)=\\int_{\\mathrm{Im}}\\chi(\\text{fibre})\\,d\\chi=\\chi(\\mathrm{Im})$ (standard over $\\mathbb C$). OK. 'q' without subscript means $q_\\eta$ (cosmetic).",
  "Uses C15 and the standard Euler-characteristic pushforward for algebraic morphisms; the image is constructible (Chevalley).",
  "$L_1$ is reused at l. 368 for the image of $\\Phi$ (a different set); this is a notation clash only, and the two uses are never combined.",
  "unclear", "Not formalisable without Euler characteristics; informally standard.",
  [], ""))
R.append(nd("C18", 0.72,
  "$\\psi:EF\\to\\mathbb PE$ has fibre over $[\\eta]$ isomorphic to $\\mathrm{Gr}_\\beta(m(\\eta))$; $\\eta\\mapsto\\chi(\\mathrm{Gr}_\\beta(m(\\eta)))$ is constructible, so $\\mathbb PE=\\bigsqcup_Y\\mathbb PE_{\\langle Y\\rangle}$ (finitely many constructible pieces of constant value) and $\\chi(EF)=\\sum_Y c_Y\\chi(\\mathbb PE_{\\langle Y\\rangle})$.",
  "No concrete counterexample: (3.9) is the standard fibration formula. Read $\\times_{\\mathbb C^*}$ as the quotient of $\\mathrm{Gr}\\times(E\\setminus0)$ by $\\lambda$ acting by scaling the $W$-component (so $V'$ is stable for $m(\\eta)$ iff $\\lambda V'$ is stable for $m(\\lambda\\eta)$). Then the fibre of $\\psi$ is $\\mathrm{Gr}_\\beta(m(\\eta))$.",
  "Decomposition (Dim04 constructibility): OK. (3.9) via GLS07 Prop 7.4.1: OK. GAP: the $\\mathbb C^*$-action and the exclusion of $\\eta=0$ are unstated, and '$m(Y)$' is undefined (it should be the common value or a representative). Fillable.",
  "Needs $E\\setminus\\{0\\}$ (since the target is $\\mathbb PE$) and the scaling action; neither is stated, both are standard.",
  "Index clash: here $\\mathbb PE_{\\langle Y\\rangle}$ are pieces of constant $\\chi(\\mathrm{Gr}_\\beta)$ (depending on $\\beta$), while Theorem 3.2 sums over $\\mathbb P\\mathrm{Ext}_Y$ indexed by isoclasses $Y$ of middle terms. The passage from one to the other (and the finiteness of the $Y$-sum) is not argued; this concerns Theorem 3.2, not (3.9) itself.",
  "unclear", "Constructible-function pushforward; not Lean-formalisable here.",
  ["$\\langle Y\\rangle$ = constant-$\\chi$ strata (the sum is finite and (3.9) is true) vs isoclass strata (true if finitely many isoclasses occur, otherwise it needs integration rather than a sum)."],
  "Hint 'EF should be a subset of Gr x PE': with $\\times_{\\mathbb C^*}$ read as a quotient it is one (up to the unstated action); not a defect."))
R.append(nd("C19", 0.78,
  "$\\Phi:EF\\to\\bigsqcup\\mathbb PE\\times\\mathrm{Gr}_{\\beta_1}(M_1)\\times\\mathrm{Gr}_{\\beta_2}(M_2)$, $(V',\\eta)\\mapsto(\\eta,V'/V'\\cap W,V'\\cap W)$; the fibre over $(\\eta,T',W')$ is $q_\\eta^{-1}(T',W')$, an affine space, so $\\chi(EF)=\\chi(\\mathrm{Im}\\Phi)$.",
  "Well-definedness on $\\mathbb C^*$-orbits: scaling the $W$-component fixes $V'\\cap W$ and $\\pi_T(V')$, so $\\Phi$ descends. Fibre over $[\\eta]$: the pairs $(V',\\lambda\\eta)$ mod $\\mathbb C^*$ are exactly the $V'$ stable for $m(\\eta)$, i.e. $q_\\eta^{-1}$. Sanity: composing with C38 fibrewise gives $\\chi(EF)=\\int_{\\mathbb PE}\\chi(\\mathrm{Gr}_\\beta(m(\\eta)))$, consistent with (3.9).",
  "Fibre identification OK; affine by C15 OK; $\\chi$ pushforward OK.",
  "Uses C15; requires the (unstated) $\\mathbb C^*$-action, as in C18.",
  "$L_1$ is reused with a different meaning than in C38 (image of $q_\\eta$); not combined, notation only. Hint 'fibres over PE not E': with $\\times_{\\mathbb C^*}$ the fibre over $[\\eta]$ is $q_\\eta^{-1}$, as claimed.",
  "unclear", "Euler characteristic fibration; informally sound.",
  [], ""))
for r in R:
    if r["exact_quote"]:
        assert r["exact_quote"] in paper
json.dump({"reviews": R}, open(os.path.join(base, "audit", "adversary_C.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("ok", len(R))
