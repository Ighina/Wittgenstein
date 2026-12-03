import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
AUD = os.path.dirname(HERE)
R = []


def rv(**k):
    base = dict(outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.8, severity=None, category=None,
                defect_location=None, exact_quote=None, evidence="", missing_hypothesis=None, stated_elsewhere=None,
                counterexample=None, checks=[], passes={}, alternate_readings=[], prover_hint="unclear",
                prover_note="", new_claim_suggested=None)
    base.update(k)
    R.append(base)


rv(claim_id="C01", confidence=0.65,
   evidence=("Statement repeats the citation-only Prop. 2.4.1(i) (C14); no proof beyond [8, Lemma 3.9] / [14, Th. 10(i)]. "
             "Independent count via central class field theory (Prop. 2.2.1 with $G=\\mathrm{Gal}(\\tilde k/k)\\cong\\mathbb Z_p^{d+1}$, "
             "$d=[k:\\mathbb Q]/2$: $H_2(G)$ rank $d(d+1)/2$, $J$-plus part rank $d(d-1)/2$, covered by at most $d$ local plus-classes and "
             "$d-1$ units) only yields $d\\le 4$, so the sharper bound $d\\le 3$ must come from the cited work; nothing in the paper "
             "contradicts it. l. 28 has a harmless typo ('of $k_{cyc}$ and $k$' should be $\\tilde k$)."),
   passes={"restate": "p odd, k CM, p split completely, Leopoldt: X(k~)=0 => [k:Q]<=6.",
           "attack": "degrees 2,4,6 consistent; crude CCFT count allows d<=4, no contradiction but no independent proof.",
           "proof_steps": "citation only: GAP (external)",
           "hypothesis_ledger": "hypotheses are those of the cited results (Leopoldt, p split).",
           "cross_statement": "consistent with l. 235 ((1+sqrt(4n-7))/2 < 3 for n<=6)."},
   prover_hint="unclear", prover_note="Not formalisable (Iwasawa theory); rests on [8, Lemma 3.9] / [14, Th. 10(i)].")

rv(claim_id="C02", confidence=0.8,
   evidence=("Proof l. 240. (<=) $X(k_{cyc})\\cong\\mathbb Z_p$ surjects onto $\\mathrm{Gal}(\\tilde k/k_{cyc})\\cong\\mathbb Z_p$ "
             "(Lemma 2.1.3, $r_2=1$), hence $L(k_{cyc})=\\tilde k$; with $G=X(k_{cyc})\\cong\\mathbb Z_p$ (the case $K=F=k_{cyc}$ via the "
             "projective-limit remark l. 118) $H_2(G)=\\Lambda^2\\mathbb Z_p=0$, so $\\mathcal K(G)=0$ and Nakayama gives $X(\\tilde k)=0$. "
             "(=>) $X(\\tilde k)=0$ gives $L(k_{cyc})=\\tilde k$, so $X(k_{cyc})=\\mathrm{Gal}(\\tilde k/k_{cyc})\\cong\\mathbb Z_p$. "
             "GAP: Prop. 2.2.1 is stated for finite $F$ and finite abelian $K/F$; its use with $F=K=k_{cyc}$ is covered only by the "
             "one-line limit remark. Known result (Minardi), as Remark 1.1.2 says."),
   passes={"restate": "[k:Q]=2, p split: X(k~)=0 iff X(k_cyc) ~= Z_p.",
           "attack": "no counterexample; matches known result.",
           "proof_steps": "surjection OK; H_2(Z_p)=0 OK; Prop 2.2.1 for infinite F: GAP (limit remark); Nakayama OK; converse OK",
           "hypothesis_ledger": "p split used in Lemma 2.1.3; Leopoldt for rank r2+1.",
           "cross_statement": "consistent with Prop 2.4.1(iv) for n=2."},
   prover_hint="unclear", prover_note="Not formalisable; known (Minardi/Itoh).")

rv(claim_id="C03", outcome="PROOF_DEFECT", error_detected=True, confidence=0.68, severity="minor",
   category="Cross-statement inconsistency",
   defect_location=("degree-6 labelling: eq. (4.1) (l. 617-620) vs Lemma 4.1.4 table and proof (l. 662, 669-670), l. 645, "
                    "and Cor 4.1.5 (l. 682-684), which fix T={p1,p2} in condition (iv)"),
   exact_quote="\\mathfrak{P}_2 := \\sigma(\\mathfrak{P}_1)",
   evidence=("Condition (iv) for degree 6 depends on which non-conjugate prime is called $\\mathfrak p_2$. The statement (l. 33) "
             "leaves the labelling free, and the only explicit labelling in the paper, (4.1), sets $\\mathfrak P_2:=\\sigma(\\mathfrak P_1)$, "
             "$\\overline{\\mathfrak P_2}:=\\sigma^4(\\mathfrak P_1)$. But Lemma 4.1.4 (and its proof l. 669-670, and l. 645) assigns the "
             "inertia generator $\\sigma|_k(\\gamma)=\\gamma x^ay^bz^c$ with $\\langle y\\rangle$ to $\\overline D_2$, i.e. "
             "$\\sigma(\\mathfrak p_1)=\\overline{\\mathfrak p_2}$ and $\\sigma^4(\\mathfrak p_1)=\\mathfrak p_2$. Corollary 4.1.5 "
             "($\\langle D_1,D_2\\rangle=\\langle\\gamma,x,y,z^{a+b}\\rangle$), which identifies (iv) with $a+b\\not\\equiv 0$, holds only "
             "for the Lemma 4.1.4 labelling. With (4.1), $T=\\{\\mathfrak p_1,\\sigma\\mathfrak p_1\\}$ and "
             "$\\mathrm{Gal}(\\tilde k/k)/\\langle D_1,D_{\\sigma\\mathfrak p_1}\\rangle\\cong\\mathbb Z_p/c$, so (iv) would read "
             "$c\\not\\equiv 0$. Script checks/C03_deg6_labelling.py:\n```\n"
             "T={p1, sigma(p1)}  (paper (4.1): P2 := sigma(P1)) -> (-c, ...)\n"
             "T={p1, sigma^4(p1)} (Lemma 4.1.4 / Cor 4.1.5 D_2) -> (a + b, ...)\n"
             "witness (2, 1, 5) |A| mod 5 = 2 a+b mod 5 = 3 c mod 5 = 0 Lemma4.1.7 quantities: 36 18\n```\n"
             "The pairs $\\{\\mathfrak P,\\sigma\\mathfrak P\\}$ and $\\{\\mathfrak P,\\sigma^4\\mathfrak P\\}$ lie in different orbits under "
             "relabelling (shift by $\\sigma$, complex conjugation), so the two versions of (iv) are not equivalent: for parameters "
             "$(a,b,c)=(2,1,5)$, $p=5$ ($A(k)=0$, $a+b\\not\\equiv0$, Lemma 4.1.7 satisfied) the paper's own Props 4.2.1/4.3.1/4.4.1 give "
             "$X(\\tilde k)=0$ while (iv) with $T$ from (4.1) fails. So Theorem 1.1.1(II) in degree 6 holds only with the labelling "
             "$\\mathfrak p_2:=N_{F/k}\\sigma^4(\\mathfrak P_1)$ implicit in Lemma 4.1.4, which the statement does not specify and (4.1) "
             "contradicts. Rest of the proof checked OK: reduction via Prop 2.4.1; degree-4 paraphrase of (iv) (every abelian "
             "p-extension unramified outside p lies in $\\tilde k$, since $M_p/k_{cyc}$ is locally unramified and $L(k_{cyc})=\\tilde k$; "
             "both conjugate pairs give the same condition); case split over $\\dim A(k)/p$ and $a+b \\bmod p$ is complete. "
             "Realisability of the witness parameters by an actual field is not established; the defect is that the definition does "
             "not match what is proved. Primary home: C47 ((4.1) labelling) / C51."),
   counterexample=("parameters p=5, (a,b,c)=(2,1,5): with (4.1) labelling (iv) fails although the paper's results give "
                   "X(k~)=0 (field realisability not shown)"),
   checks=["checks/C03_deg6_labelling.py"],
   passes={"restate": ("deg 4/6: X(k~)=0 iff (i) A(k) trivial or non-trivial cyclic, (ii) A=D, (iii) X(k_cyc) ~= Z_p^{n/2}, "
                       "(iv) no non-trivial p-ext unramified outside S and split at T."),
           "attack": ("deg 4: (iv) symmetric under swapping the conjugate pairs (a+b; a-b for V4) - OK. deg 6: (iv) depends on "
                      "orbit class of T; the two classes give a+b vs c."),
           "proof_steps": ("Prop 2.4.1 reduction OK; deg4 (iv)<=>a+b!=0 OK; Prop 3.1.7 OK; deg6 Cor 4.1.5 WRONG under (4.1) "
                           "labelling, OK under Lemma 4.1.4 labelling; case split complete."),
           "hypothesis_ledger": "Leopoldt, p split, CM all used; the labelling of T is an unstated hypothesis.",
           "cross_statement": "(4.1) P2:=sigma(P1) contradicts Lemma 4.1.4 and l. 645 sigma(D_p1)=D_{p~2}."},
   alternate_readings=["T labelled as in (4.1): (iv) <=> c != 0 mod p, so the theorem as proved does not match",
                       "T labelled as in Lemma 4.1.4 (p2 = sigma^4 p1): consistent with the proofs",
                       "arbitrary labelling: (iv) is not well defined"],
   prover_hint="unclear",
   prover_note="Not formalisable; decisive linear algebra: <D1, D_{sigma p1}> gives z^c, <D1, D_{sigma^4 p1}> gives z^{a+b}.")

rv(claim_id="C04", confidence=0.85,
   evidence=("Non-trivial cyclic A(k) (Cor 3.1.5(ii): $a,b\\not\\equiv0$, $a^2+b^2\\equiv0$) forces $a+b\\not\\equiv0$, else "
             "$2a^2\\equiv0$, $a\\equiv0$. For the (2,2) case (§3.2, Table 1 missing) recomputed from Lemma 3.2.1: A(k) is presented by "
             "$\\begin{pmatrix}a&-a\\\\b&b\\end{pmatrix}$ (det $2ab$), $\\langle D_p,D_{\\bar p}\\rangle=\\langle\\gamma,x,y^{a-b}\\rangle$, "
             "so (iv) iff $a-b\\not\\equiv0$; cyclic means exactly one of $a,b\\equiv0$, hence $a-b\\not\\equiv0$. "
             "checks/C04_C05_rank_cases.py: `p=3..13: deg4 C4/D8 cyclic & a+b=0: []; deg4 V4 cyclic & a-b=0: []`. "
             "Lemma 3.1.3 / 3.2.1 orbit formulas and the Lemma 3.1.6 matrix re-derived by hand."),
   checks=["checks/C04_C05_rank_cases.py"],
   passes={"restate": "[k:Q]=4, A(k) non-trivial cyclic: (i)-(iii) => (iv).",
           "attack": "exhaustive mod p, p<=13: no counterexample in either Galois type.",
           "proof_steps": "Cor 3.1.5 rank criteria OK; (iv)<=>a+b!=0 OK; (2,2) case not written (GAP, filled above).",
           "hypothesis_ledger": "'cyclic' = non-trivial cyclic; p odd used (2a^2=0 => a=0).",
           "cross_statement": "consistent with Prop 3.1.7."},
   alternate_readings=["'cyclic' including the trivial group: then the claim would also make (iv) redundant when A(k)=0, which "
                       "is not proved; (i) separates the two cases, so the charitable reading is non-trivial cyclic"],
   prover_hint="prove",
   prover_note="F_p algebra: rank 2 of [[a,b],[-b,a]] (resp. [[a,-a],[b,b]]) implies a+b (resp. a-b) nonzero mod odd p.")

rv(claim_id="C05", confidence=0.88,
   evidence=("Remark 4.3.2: with $b\\equiv-a$, $|A|=(2a+c)(a-c)^2$ (sympy difference 0) and $2a+c\\equiv c-a \\pmod 3$, so "
             "$|A|\\equiv(c-a)^3$; $|A|\\equiv0$ forces $c\\equiv a$, then all three minors vanish, contradicting Cor 4.1.6(ii). "
             "Exhaustive check: `p=3: Cor4.1.6 equivalences match rank: True; #(cyclic & a+b=0) = 0`; for p=5,7,11,13 such triples "
             "exist (e.g. (1,4,3) mod 5), so p=3 is essential. Then (i)-(iii) with A(k) cyclic give a+b not 0 mod 3, i.e. (iv) by "
             "Cor 4.1.5 (subject to the labelling caveat reported on C03)."),
   checks=["checks/C04_C05_rank_cases.py"],
   passes={"restate": "p=3, [k:Q]=6, A(k) non-trivial cyclic: (i)-(iii) => (iv).",
           "attack": "brute force over F_3^3: no cyclic case with a+b=0.",
           "proof_steps": "|A| reduction OK; c=a => minors 0 OK; contradiction OK.",
           "hypothesis_ledger": "p=3 essential (counterexamples mod 5).",
           "cross_statement": "(iv)<=>a+b!=0 relies on Cor 4.1.5; see C03 labelling issue."},
   alternate_readings=["'cyclic' including trivial: fails (A(k)=0 with a+b=0 mod 3 possible when c != a)"],
   prover_hint="prove",
   prover_note="Decide over ZMod 3 by exhaustion: rank 2 of [[a,b,c],[-c,a,b],[-b,-c,a]] implies a+b != 0.")

rv(claim_id="C14", confidence=0.65,
   evidence=("Citation only ([8, Lemma 3.9] or [14, Th. 10(i)]). A crude independent count via Prop 2.2.1 gives only "
             "[k:Q]<=8, so the bound is not reproducible from the paper's own tools, but no inconsistency was found."),
   passes={"restate": "X(k~)=0 => [k:Q]<=6.", "attack": "none found", "proof_steps": "external citation: GAP",
           "hypothesis_ledger": "hypotheses match the cited setting", "cross_statement": "used in the l. 235 bound."},
   prover_hint="unclear", prover_note="Not formalisable; external.")

rv(claim_id="C17", confidence=0.85,
   evidence=("Independent argument confirms it. Let $M\\subset L(k)$ be the fixed field of $D(k)$. Since $k_{cyc}/k$ is totally "
             "ramified at each prime above p ($k_v=\\mathbb Q_p$), $M\\cap k_{cyc}=k$ and $Mk_{cyc}/k_{cyc}$ is unramified with every "
             "prime above p split, so it is a quotient of $X'(k_{cyc})$. By Prop 2.4.1(iv), $\\Gamma$ acts trivially on $X(k_{cyc})$, "
             "so Cor 2.3.2 gives $X'(k_{cyc})^-=0$, and $X'(k_{cyc})^+$ is a quotient of $X(k_{cyc})^+=0$. Hence $M=k$, i.e. "
             "$A(k)=D(k)$. Matches [25, Prop 4.3]."),
   passes={"restate": "X(k~)=0 => A(k)=D(k).", "attack": "no counterexample",
           "proof_steps": "citation; independent derivation above OK",
           "hypothesis_ledger": "p split (total ramification in k_cyc), Leopoldt (X^+=0).",
           "cross_statement": "same route as the proof of Lemma 3.1.3."},
   prover_hint="unclear", prover_note="Not formalisable; follows from Cor 2.3.2 + Prop 2.4.1(iv).")

rv(claim_id="C45", confidence=0.9,
   evidence=("Enumerated the transitive subgroups of $C_2\\wr S_3\\le S_6$ (blocks = conjugate pairs) that contain the central "
             "involution $j$ (checks/C45_sextic_CM_groups.py):\n```\norder 6 abelian cyclic : C6\n"
             "order 12 #inv=7 #ord4=0 : D12\norder 24 |G'|=4 #inv=7 : C2^3 x| C3\norder 48 : C2^3 x| S3\n```\n"
             "These are exactly the four types of Lemma 4.1.1 (Dic3 is excluded because lifts of transpositions square to (1,1,0), "
             "never to j). The presentations were checked by hand (yxy^{-1}=x^2 is consistent with y swapping a,b)."),
   checks=["checks/C45_sextic_CM_groups.py"],
   passes={"restate": "The Galois group of the closure of a sextic CM field is one of C6, D12, C2^3:C3, C2^3:S3.",
           "attack": "exhaustive subgroup enumeration", "proof_steps": "cited; verified",
           "hypothesis_ledger": "uses that the closure of a CM field is CM, so j is central",
           "cross_statement": "sigma=abcx of order 6 (C46) not checked here."},
   prover_hint="prove", prover_note="Finite group enumeration in S6 (decide).")

json.dump({"reviews": R}, open(os.path.join(AUD, "audit", "adversary_B01.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
t = open(os.path.join(os.path.dirname(AUD), "paper.md"), encoding="utf-8").read()
for r in R:
    if r["exact_quote"]:
        assert r["exact_quote"] in t, r["claim_id"]
print("ok", len(R))
