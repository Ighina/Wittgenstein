import json, os
AUD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
paper = open(os.path.join(os.path.dirname(AUD), "paper.md"), encoding="utf-8").read()
q37 = r"since \( T \) appears in the right hand of the above equation, we have \( Y = T \) for all \( Y \) in the right hand of the above equation, which implies that"
q36 = r"It implies that there exists a short exact sequence"
q35 = r"It is easy to see that there exists an exact sequence"
for q in (q37, q36, q35):
    assert q in paper, q


def R(**k):
    base = dict(claim_id=None, outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.0,
                severity=None, category=None, defect_location=None, exact_quote=None, evidence="",
                missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[],
                passes={}, alternate_readings=[], prover_hint="unclear", prover_note="",
                new_claim_suggested=None)
    base.update(k)
    return base


reviews = [
R(claim_id="C25", confidence=0.95, checks=["checks/C25_reindex.py"],
  evidence="With $b_i=2d_i$ (HL16 convention; (4.1) uses $b_i$ without defining it, but l. 461 uses $b_{ii}=2d_i$), the KR monomial of $W^{(i)}_{k,r-(2k-1)d_i}$ is $\\prod_{j=0}^{k-1}Y_{i,r-(2k-1)d_i+2jd_i}$; substituting $s=k-j$ gives $\\prod_{s=1}^kY_{i,r-(2s-1)d_i}$. Script output: `instances 744 mismatches 0` (d in {1,2,3}, k in 0..7, r in -30..0). All indices are $\\le r-d_i\\le 0$ when $(i,r)\\in V^-$. Under the misreading $b_i=d_i$ it fails (`b_i=d_i reading: [-3, -2] vs [-3, -1]`), but that reading contradicts HL16 and l. 461.",
  passes={"restate": "multiset {r-(2k-1)d+2jd : 0<=j<k} = {r-(2s-1)d : 1<=s<=k}",
          "attack": "k=0 (empty=empty), k=1, d=1..3, exhaustive small range: no mismatch",
          "proof_steps": "reindex s=k-j: OK",
          "hypothesis_ledger": "needs b_i=2d_i; implicit (HL16), recorded in assumptions.md",
          "cross_statement": "consistent with z_{i,r} step b_ii=2d_i (l. 461) and the (4.5) shift 2kd_i"},
  alternate_readings=["b_i = b_ii = 2d_i: holds", "b_i = d_i: fails for k>=2; uncharitable (contradicts l. 461 and HL16)"],
  prover_hint="prove", prover_note="Multiset/Finset image equality via the bijection s = k - j (j in [0,k) <-> s in [1,k]), with b_i := 2 d_i."),
R(claim_id="C26", confidence=0.8,
  evidence="Cited result [HL16, Thm 4.8]; no proof in the paper. Prefactor checked in C25. The F-polynomial subscript is printed $K_{i,r}^{(i)}$ where $K_{k,r}^{(i)}$ (l. 471: kernel of $I_{i,r}\\to I_{i,r-kb_{ii}}$) is meant: a typo, not a mathematical error. For $k=0$ ($k\\in\\mathbb N$) $K_0$ is undefined (l. 473 has $k>0$) but both sides are 1 under the natural convention. $\\Phi(q^{r-kd_i}K_k^{(i)})=K^{(i)}_{k,r}$ with the (4.5) shift $2kd_i=kb_{ii}$ is consistent.",
  passes={"restate": "chi_q^-(W^{(i)}_{k,r-(2k-1)d_i}) = (prod_s Y_{i,r-(2s-1)d_i}) F_{K^{(i)}_{k,r}}(v=A^{-1})",
          "attack": "k=0, k=1 boundary consistent; highest monomial matches the KR monomial",
          "proof_steps": "cited; none",
          "hypothesis_ledger": "(i,r) in V^-, b_i=2d_i implicit",
          "cross_statement": "subscript typo K_{i,r} vs K_{k,r}; otherwise consistent with l. 471/485"},
  alternate_readings=["F_{K_{i,r}^{(i)}} literally: meaningless (typo); charitable reading K_{k,r}^{(i)}"],
  prover_hint="unclear", prover_note="Citation to HL16 Thm 4.8 on q-characters; only the C25 reindexing is formalisable."),
R(claim_id="C27", confidence=0.4,
  evidence="The defects of the proof of (=>) live in the steps C36 and C37 and are reported there. Additional gap: the first line of the proof (existence of a rigid $T$ with $F_T=F_{M_1}F_{M_2}$) needs that the simple $L_1\\otimes L_2$ corresponds to a cluster monomial, i.e. real simple $\\Rightarrow$ cluster monomial or $m_1m_2$ a cluster monomial; Theorem 4.2/[KKOP24] give only cluster monomial $\\Rightarrow$ real simple. 'Ext over $\\mathcal A$' read as over the Jacobian algebra $A$ (assumptions.md). The statement is a plausible compatibility criterion but is not established by this proof.",
  passes={"restate": "L1⊗L2 simple => Ext^1_A(M1,M2)=0",
          "attack": "no concrete counterexample constructible from the paper's data",
          "proof_steps": "existence of T: GAP; SES: WRONG/unjustified (C36); 'Y=T for all Y': WRONG (C37); F_T=2F_T: follows only from the WRONG step",
          "hypothesis_ledger": "uses Theorem 3.2 (C17) and implicitly (3.2) to equate chi(PExt12)=chi(PExt21)",
          "cross_statement": "in the split case T is absent from the Theorem 3.2 RHS (sum over nonzero classes)"},
  prover_hint="unclear", prover_note="Not formalisable here (q-characters); the proof as written is invalid at C37."),
R(claim_id="C28", confidence=0.55,
  evidence="Ext$^1(M_1,M_2)=0$ gives Ext$^1(M_2,M_1)=0$ via (3.2) (C12); with $M_i$ rigid, $M_1\\oplus M_2$ is rigid: OK given C12. $\\chi_q^-(L_1\\otimes L_2)=z^{g_1+g_2}F_{M_1}F_{M_2}=z^{g_1+g_2}F_{M_1\\oplus M_2}$ by C11: OK. 'which is a cluster monomial': GAP. A rigid module gives a cluster monomial only when its summands lie in a common (reachable) cluster; for Jacobian algebras the compatibility criterion (Cerulli Irelli-Keller-Labardini-Plamondon) is vanishing of the $E$-invariant $\\dim\\mathrm{Hom}(M,\\tau N)$, which matches Ext$^1$ only in a 2-CY-type situation, and the paper gets that only through (3.2). Last step: a cluster monomial is $\\chi_q^-$ of a real simple $L$, and injectivity of $\\chi_q^-$ on $K_0$ gives $[L_1\\otimes L_2]=[L]$, so $L_1\\otimes L_2\\cong L$ is simple: OK.",
  passes={"restate": "Ext^1_A(M1,M2)=0 => L1⊗L2 simple",
          "attack": "none concrete",
          "proof_steps": "rigid: OK (via C12); product formula: OK (C11); rigid => cluster monomial: GAP; => simple: OK",
          "hypothesis_ledger": "needs the C12 duality and reachability/compatibility",
          "cross_statement": "depends on C12 holding for these modules (locally free images, per assumptions.md)"},
  prover_hint="unclear", prover_note="Informal; hinges on rigid direct sum => cluster monomial (compatibility via the E-invariant)."),
R(claim_id="C32", confidence=0.45,
  evidence="Proof steps: C34 (g'=g1+g2): OK. C35 (existence of the SES): does not follow, reported on C35. The final step 'T rigid => T is the generic extension' is OK once T is a middle term: the extension locus in rep(A, dim) is irreducible (image of an affine space) and T's orbit is open (rigid, Voigt), hence dense in the locus. The proof text is fragmented: the proof of Lemma 4.4 (l. 575-594) and of Theorem 2.3 are interleaved inside it (editorial). The statement is plausible (analogue of [LM21, Conj 5.1]) but is not proved here.",
  passes={"restate": "head(L1⊗L2) ↔ cluster monomial m with module M => M ≅ M1*M2 or M2*M1",
          "attack": "i-boxes [a,b],[b,c]: g1+g2 = e_a - e_c, T=M[a,c]; consistent, no counterexample",
          "proof_steps": "product of chi: OK; g'=g1+g2: OK; SES: WRONG/unjustified (C35); rigid => generic: OK",
          "hypothesis_ledger": "real simples; head simple (automatic for real L_i)",
          "cross_statement": "uses C11, C34, C35"},
  prover_hint="unclear", prover_note="Not formalisable; the open step is the SES of C35."),
R(claim_id="C34", confidence=0.75,
  evidence="The head of $L_1\\otimes L_2$ has highest $\\ell$-weight monomial equal to the product of those of $L_1,L_2$, i.e. $z^{g_1+g_2}$. $F_T$ has constant term 1, so the highest monomial of $z^{g'}F_T$ is $z^{g'}$. The $z_{i,r}$ are multiplicatively independent (triangular in the $Y_{i,r}$), so $g'=g_1+g_2$. The wording 'dominant monomial is unique' is inaccurate (tensor products have several dominant monomials; the highest $\\ell$-weight monomial is unique), but the conclusion holds. $P$ is unspecified but irrelevant.",
  passes={"restate": "z^{g'} = z^{g1+g2} => g'=g1+g2",
          "attack": "none",
          "proof_steps": "highest-monomial comparison: OK",
          "hypothesis_ledger": "needs F_T(0)=1 and independence of the z-monomials",
          "cross_statement": "OK"},
  prover_hint="prove", prover_note="Injectivity of g -> z^g (z_{i,r} triangular in Y) plus constant term of F equal to 1."),
R(claim_id="C35", outcome="PROOF_DEFECT", error_detected=True, confidence=0.7, severity="critical",
  category="Invalid inference", defect_location="proof of Theorem 4.5, l. 598-614", exact_quote=q35,
  evidence="The only data are the injective (co)presentations $0\\to M_i\\to I_1^{g_i^-}\\to I_2^{g_i^+}\\to0$, $0\\to T\\to I_1^{g'_-}\\to I_2^{g'_+}\\to0$ and the numerical equality $g'=g_1+g_2$ (C34). Equal g-vectors give no morphism $M_1\\to T$ or $T\\to M_2$. Also $g'_\\pm\\neq g_1^\\pm+g_2^\\pm$ in general because of sign cancellation: i-boxes $[a,b],[b,c]$ give $g_1=e_a-e_b$, $g_2=e_b-e_c$, $g'=e_a-e_c$, so T's presentation is not the direct sum of those of $M_1,M_2$ and no horseshoe-type comparison is available. The SES is only asserted ('It is easy to see') and it is the whole content of Theorem 4.5; the next step (rigid middle term => generic extension) is fine. $M_{L_1},M_{L_2}$ is undefined notation for $M_1,M_2$.",
  passes={"restate": "g'=g1+g2 and presentations => SES 0→M1→T→M2→0 or reverse; T rigid => T=M1*M2 or M2*M1",
          "attack": "cancellation example above; no counterexample to the conclusion found",
          "proof_steps": "presentations: OK; SES: WRONG (no argument, numerical data insufficient); rigid => generic: OK",
          "hypothesis_ledger": "uses only the g-vector equality",
          "cross_statement": "same unjustified pattern as C36"},
  prover_hint="unclear", prover_note="Would need an index-additivity (Palu-type) argument in a 2-CY setting; not formalisable here."),
R(claim_id="C36", outcome="PROOF_DEFECT", error_detected=True, confidence=0.7, severity="critical",
  category="Invalid inference", defect_location="proof of Proposition 4.3, l. 509-519", exact_quote=q36,
  evidence="From $F_{M_1}F_{M_2}=F_T$ and $g_T=g_{M_1}+g_{M_2}$ (numerical invariants) no maps between $M_1,M_2,T$ follow. These data are exactly those of $T=M_1\\oplus M_2$ (C11 gives $F_{M_1}F_{M_2}=F_{M_1\\oplus M_2}$, and g is additive), for which an SES exists but is split. Either the SES is split, and then T is not the middle term of any nonzero class, so C37's 'T appears in the right hand' fails (the sum in Theorem 3.2 runs over $\\mathbb P\\mathrm{Ext}$, i.e. nonzero classes, and by Miyata's theorem a sequence of finite-dimensional modules with middle term $\\cong M_1\\oplus M_2$ splits). Or it is non-split, which the paper does not justify. The existence of rigid $T$ also needs that the simple $L_1\\otimes L_2$ corresponds to a cluster monomial (the converse of KKOP), which is not supplied.",
  passes={"restate": "F and g equalities => SES with middle term T",
          "attack": "T = M1⊕M2 satisfies all hypotheses; then the SES is split",
          "proof_steps": "existence of T: GAP; SES: WRONG/unjustified",
          "hypothesis_ledger": "rigidity of T unused",
          "cross_statement": "the split case contradicts the use in C37"},
  prover_hint="unclear", prover_note="Informal; the conclusion actually available is T ≅ M1⊕M2 (if the g-vector determines rigid modules), which does not feed C37."),
R(claim_id="C37", outcome="PROOF_DEFECT", error_detected=True, confidence=0.8, severity="critical",
  category="Invalid inference", defect_location="proof of Proposition 4.3, l. 521-533", exact_quote=q37,
  evidence="Theorem 3.2 with $F_{M_1}F_{M_2}=F_T$ gives $\\chi(\\mathbb P\\mathrm{Ext}^1(M_1,M_2))F_T=\\sum_Y c_YF_Y$, with $Y$ ranging over middle terms of nonzero extension classes in both directions. Even if T is one of the Y (itself unjustified, see C36), it does not follow that every Y equals T: the strata $\\mathbb P\\mathrm{Ext}_Y$ partition $\\mathbb P\\mathrm{Ext}$ by isomorphism class of the middle term, and in general several classes occur. Only after assuming all Y=T does one get $dF_T=(d+d)F_T$ with $d=\\chi(\\mathbb P^{d-1})=\\dim\\mathrm{Ext}^1$ (using (3.2) for the second direction), hence $F_T=2F_T$. The contradiction therefore rests on a non sequitur, and direction (=>) of Proposition 4.3 is unproved. In the split case of C36 ($T\\cong M_1\\oplus M_2$), T does not appear on the right at all.",
  passes={"restate": "Ext≠0 + Thm 3.2 + F_{M1}F_{M2}=F_T => contradiction",
          "attack": "strata with distinct middle terms; a split T is absent from the RHS",
          "proof_steps": "apply Thm 3.2: OK; 'T appears on RHS': GAP; 'Y=T for all Y': WRONG; F_T=2F_T: follows only from the WRONG step (and uses chi(PExt12)=chi(PExt21) via (3.2))",
          "hypothesis_ledger": "Ext≠0 used for d≥1",
          "cross_statement": "inconsistent with the split reading of C36"},
  prover_hint="refute", prover_note="The inference 'T occurs among the Y => all Y = T' is invalid; any stratification with at least two middle-term classes is a witness."),
]
out = os.path.join(AUD, "audit", "adversary_E.json")
json.dump({"reviews": reviews}, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok", len(reviews), out)
