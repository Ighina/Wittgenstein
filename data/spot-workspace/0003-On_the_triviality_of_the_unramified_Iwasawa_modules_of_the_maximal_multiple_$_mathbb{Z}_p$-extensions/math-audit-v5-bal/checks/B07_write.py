import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
AUD = os.path.dirname(HERE)
CK = ["checks/B07_deg6_linear_algebra.py"]
R = []


def rev(**k):
    base = dict(claim_id=None, outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.8,
                severity=None, category=None, defect_location=None, exact_quote=None, evidence="",
                missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=CK,
                passes={}, alternate_readings=[], prover_hint="prove", prover_note="",
                new_claim_suggested=None)
    base.update(k)
    R.append(base)


rev(claim_id="C47", outcome="PROOF_DEFECT", error_detected=True, confidence=0.7, severity="critical",
    category="Cross-statement inconsistency",
    defect_location="labelling (4.1), l. 618-620, versus proof of Lemma 4.1.3 (l. 645) and proof/table of Lemma 4.1.4 (l. 660-670)",
    exact_quote=r"\mathfrak{P}_2 := \sigma(\mathfrak{P}_1)",
    evidence=(
        "(4.1) defines $\\mathfrak P_2:=\\sigma(\\mathfrak P_1)$, $\\overline{\\mathfrak P_2}:=\\sigma^4(\\mathfrak P_1)$. "
        "But the proof of Lemma 4.1.3 says 'by the definition of these prime ideals (4.1), we have σ(D𝔭₁) = D_{𝔭̃₂}' "
        "(the conjugate prime), and the proof of Lemma 4.1.4 assigns $\\overline{D_2}=\\langle\\sigma|_k(\\gamma)\\rangle\\times\\langle y\\rangle$ "
        "and $D_2=\\langle(\\sigma|_k)^4(\\gamma)\\rangle\\times\\langle y^{-1}\\rangle$, i.e. it uses "
        "$\\sigma(\\mathfrak P_1)=\\overline{\\mathfrak P_2}$, $\\sigma^4(\\mathfrak P_1)=\\mathfrak P_2$, the opposite of (4.1). "
        "This is load-bearing: with the table, $\\langle D_1,D_2\\rangle=\\langle\\gamma,x,y,z^{a+b}\\rangle$ (Cor. 4.1.5, criterion $a+b\\not\\equiv0$); "
        "with (4.1) as printed, $D_2=\\langle\\gamma x^a y^b z^c\\rangle\\times\\langle y\\rangle$ and $\\langle D_1,D_2\\rangle=\\langle\\gamma,x,y,z^{c}\\rangle$, "
        "so the criterion would be $c\\not\\equiv 0$. Script output: 'C51 join: z-exponent after reducing by g,x,y: a + b ; with (4.1) labelling D2=<s(g),y>: z-exp c'. "
        "Also, the displayed statement of Lemma 4.1.3 reads $(\\sigma|_k)^3(D_1)=D_1$ and gives $D_2$ for both $\\sigma$ and $\\sigma^4$; "
        "these cannot all hold ($\\sigma^3$ is complex conjugation, $D_1\\neq\\overline{D_1}$ generically). That may be lost overlines in transcription, "
        "so it is secondary. The defect lives between (4.1) and Lemmas 4.1.3/4.1.4/Cor. 4.1.5: the a+b criterion of §4 holds only under the swapped labelling."),
    passes={"restate": "Labelling of the six primes above p by powers of sigma (order 6, sigma^3 = complex conjugation); transport of decomposition groups by sigma|_k.",
            "attack": "Compared (4.1) with every later use; computed the join <D1,D2> under both labellings.",
            "proof_steps": "pi isomorphisms D_P -> D_p OK; 'by (4.1), sigma(D_P1)=D_{P2bar}' WRONG relative to (4.1) as printed; action on generated group OK (A(k)=D(k)); trivial action on Gal(k_cyc/k) OK",
            "hypothesis_ledger": "A(k)=D(k) for generation; split completely for pi isomorphisms; CM for sigma^3 = J.",
            "cross_statement": "(4.1) vs Lemma 4.1.4 table vs Cor 4.1.5: inconsistent labelling of p2 / p2bar."},
    alternate_readings=["If (4.1) read P2bar := sigma(P1), P2 := sigma^4(P1), everything downstream is consistent; the defect is the printed (4.1) (or equivalently the table)."],
    prover_hint="unclear",
    prover_note="Not formalisable; linear-algebra shadow: under (4.1) the join is <g,x,y,z^c>, under the table <g,x,y,z^{a+b}>.")

rev(claim_id="C49", confidence=0.75,
    evidence=(
        "Table verified against the orbit computation (C50): with $s(x)=y,s(y)=z,s(z)=x^{-1}$, $s(\\gamma)=\\gamma x^ay^bz^c$, "
        "the exponents of $s^k(\\gamma)$, $k=1..5$, match $\\overline{D_2},D_3,\\overline{D_1},D_2,\\overline{D_3}$ and $s^6(\\gamma)=\\gamma$. "
        "Conjugation check: $s^3(D_2)=s^7(D_1)=s(D_1)=\\overline{D_2}$. The only inconsistency is with labelling (4.1) (reported on C47). "
        "$X(k_{cyc})=\\langle x,y,z\\rangle$ via $X'(k_{cyc})=0$ (Cor 2.3.2 + Prop 2.4.1(iv)) and $\\mathrm{Gal}=\\langle\\gamma,x,y,z\\rangle$ via $A(k)=D(k)$ mirror Lemma 3.1.3; "
        "rank 4 = r2+1 consistent."),
    passes={"restate": "Z_p-basis (gamma,x,y,z) of Gal(k~/k) in which the six decomposition/inertia groups have the displayed form.",
            "attack": "Recomputed orbit; checked conjugate pairs; checked rank Z_p^{r2+1}=Z_p^4.",
            "proof_steps": "x choice OK; y,z via sigma OK; sigma^3=-1 on X OK; X=<x,y,z> OK; sigma(gamma)=gamma x^a y^b z^c OK; table OK modulo (4.1) labelling",
            "hypothesis_ledger": "(III)(iv) for X'=0; A(k)=D(k) for generation; CM for J=sigma^3.",
            "cross_statement": "Consistent with C50, C51, C54, C55; inconsistent with (4.1) (C47)."},
    prover_hint="unclear", prover_note="Arithmetic core is C50 (ring); lemma itself not formalisable.")

rev(claim_id="C50", confidence=0.97,
    evidence="Script: 's^1..s^5(gamma) matches paper: True' for all five; 's^6(gamma)= [1, 0, 0, 0]'; 's^3 on X = -1: True'.",
    passes={"restate": "s linear on Z_p^4, s(x)=y, s(y)=z, s(z)=-x, s(g)=g+(a,b,c); closed forms of s^k(g), k=2..5.",
            "attack": "symbolic iteration (sympy)", "proof_steps": "each iterate OK",
            "hypothesis_ledger": "commutative ring only", "cross_statement": "matches Lemma 4.1.4 table"},
    prover_hint="prove", prover_note="Unfold the linear map on basis vectors, funext per coordinate, ring.")

rev(claim_id="C51", confidence=0.65,
    evidence=(
        "With the Lemma 4.1.4 table, $D_1=\\langle\\gamma,x\\rangle$, $D_2=\\langle\\gamma x^{-b-c}y^{a-c}z^{a+b},y\\rangle$, so "
        "$\\langle D_1,D_2\\rangle=\\langle\\gamma,x,y,z^{a+b}\\rangle$ (script), which is everything iff $a+b\\in\\mathbb Z_p^\\times$. "
        "Under (4.1) as printed it would be $\\langle\\gamma,x,y,z^c\\rangle$ - reported on C47. "
        "GAP (not a finding): passing from 'join is everything' to 'no non-trivial p-extension unramified outside S and split at T' needs that such "
        "extensions sit inside $\\tilde k$ (torsion of the S-ramified abelian group contributes nothing); the paper says 'follows directly', as in the degree-4 analogue (l. 415)."),
    passes={"restate": "No nontrivial p-ext of k completely decomposed at p1,p2, unramified outside {p3,p1bar,p2bar,p3bar} iff a+b not = 0 mod p.",
            "attack": "Computed join; considered labelling swap.",
            "proof_steps": "join OK; join=whole <=> criterion GAP (standard)",
            "hypothesis_ledger": "implicitly (III) and Leopoldt",
            "cross_statement": "depends on table labelling of C49, contrary to (4.1) (C47)."},
    prover_hint="prove", prover_note="Shadow: span{e_g,e_x,e_y,(a+b)e_z} = Z_p^4 iff a+b is a unit.")

rev(claim_id="C52", confidence=0.97,
    evidence="Script: 'C52 det A = a**3 + 3*a*b*c - b**3 + c**3 ; |A|-det = 0'. Holds over any commutative ring.",
    passes={"restate": "det [[a,b,c],[-c,a,b],[-b,-c,a]] = (a-b+c)((a^2+bc)+(b^2-ac)+(c^2+ab))",
            "attack": "sympy expand", "proof_steps": "OK", "hypothesis_ledger": "none",
            "cross_statement": "matches C54 use"},
    prover_hint="prove", prover_note="Matrix.det_fin_three then ring.")

rev(claim_id="C53", outcome="PROOF_DEFECT", error_detected=True, confidence=0.8, severity="minor",
    category="Sign/Arithmetic error",
    defect_location="proof of Corollary 4.1.6, rank display after A' (l. 731-739)",
    exact_quote=r"A(k) = 0 & \Longleftrightarrow \text{rank } \overline{A'} = 3",
    evidence=(
        "$A'$ is a $4\\times4$ presentation matrix of $A(k)$ over $\\mathbb Z_p$, so $\\dim_{\\mathbb F_p}A(k)/pA(k)=4-\\mathrm{rank}\\,\\overline{A'}$. "
        "Hence $A(k)=0\\iff\\mathrm{rank}\\,\\overline{A'}=4$, cyclic $\\iff3$, dim 2 $\\iff2$. The printed 3/2/1 are carried over from the $3\\times3$ matrix of Cor. 3.1.5. "
        "Script (p=3,5,7,11, all (a,b,c)): printed correspondence fails in 1826 instances, e.g. '(3, 0, 0, 1, 4, 0)' = p=3,(a,b,c)=(0,0,1): rank 4, dim 0; "
        "'(3, 0, 1, 1, 3, 1)': rank 3, dim 1. Local repair: ranks 3/2/1 are right for the $3\\times3$ block $A$ defined in the next line (rank A = rank A' - 1 asserted in script), "
        "and Cor 4.1.6 (i)-(iii) is still true (C54). Severity minor."),
    counterexample="p=3, (a,b,c)=(0,0,1): rank(A' mod 3)=4 and A(k)=coker=0, but the display says A(k)=0 iff rank 3.",
    passes={"restate": "A(k)=coker(A'), A' 4x4; displayed: A(k)=0 iff rank A'bar=3, cyclic iff 2, dim 2 iff 1.",
            "attack": "exhaustive mod-p enumeration",
            "proof_steps": "presentation OK; rank count WRONG by one (4/3/2 for A', or 3/2/1 for A)",
            "hypothesis_ledger": "dim<=2 standing (III)",
            "cross_statement": "Cor 3.1.5 analogue had a 3x3 matrix where 3/2/1 is correct."},
    prover_hint="refute", prover_note="Witness p=3,(a,b,c)=(0,0,1): A' mod 3 invertible (rank 4), coker 0, rank != 3.")

rev(claim_id="C54", confidence=0.9,
    evidence=(
        "Exhaustive check over p=3,5,7,11 and all (a,b,c) mod p: (i)-(iii) agree with the true $\\dim_{\\mathbb F_p}\\mathrm{coker}(A'\\bmod p)$ "
        "in every instance (script: 'mismatches ... [] 0'). The 2x2 minors of A are exactly $a^2+bc$, $b^2-ac$, $c^2+ab$ up to sign "
        "(script), so the minor list is complete. a=b=c=0 (dim 3) is excluded by (III)/Prop 2.4.1(ii) and correctly not covered by (iii). "
        "'Cyclic' in (ii) = non-trivial cyclic. The intermediate rank display is off by one (C53) but the conclusion is correct via the 3x3 A."),
    passes={"restate": "Mod p: A(k)=0 iff detA!=0; nontrivial cyclic iff detA=0 and some 2x2 minor !=0; dim 2 iff all minors 0 and A!=0.",
            "attack": "enumeration", "proof_steps": "presentation OK; rank display WRONG (C53, harmless); det identity OK (C52)",
            "hypothesis_ledger": "(III) dim<=2 excludes rank 0",
            "cross_statement": "consistent with Remark 4.3.2 and l. 1113 uses"},
    prover_hint="prove", prover_note="Over ZMod p: rank of 3x3 matrix via det and 2x2 minors; cokernel identification out of scope.")

rev(claim_id="C55", confidence=0.7,
    evidence=(
        "Linear algebra verified: $\\langle I_1,\\overline{I_1},\\overline{I_2},D_2\\rangle=\\langle\\gamma,y,x^az^c,x^{-b-c}z^{a+b}\\rangle$ "
        "($\\overline{I_1}$ redundant: exponents equal $I_2+\\overline{I_2}$ mod $\\gamma$, script '[0, 0, 0]'); determinants "
        "$a(a+b)+c(b+c)$ and $b(a+b)-c(a-c)$ equal the claimed sums (script differences 0). "
        "The arithmetic input (rank Gal(K/k)=1, finite splitting of p2 resp. p1) comes from Fujii [7, Lemmas 2(2), 3], external; same pattern as Remark 3.1.4(ii). "
        "Non-vanishing is in Z_p (not mod p), which is what finite index gives. Bars lost in transcription ('⟨I_1, I_1, I_2, D_2⟩') restored as above."),
    passes={"restate": "(a^2+bc)+(c^2+ab) != 0 and (b^2-ac)+(c^2+ab) != 0 in Z_p.",
            "attack": "verified subgroup generators and determinants symbolically",
            "proof_steps": "K unramified outside {p3,p3bar} OK; rank 1 & finite splitting from [7] GAP (external); generators OK; det OK",
            "hypothesis_ledger": "[7] hypotheses (CM, p split, Leopoldt) all standing",
            "cross_statement": "uses table labelling of C49; consistent"},
    alternate_readings=["Garbled '⟨I_1, I_1, I_2, D_2⟩' read with bars restored; generators then match exactly."],
    prover_hint="unclear", prover_note="Only determinant identities formalisable (ring); non-vanishing depends on Fujii [7].")

json.dump({"reviews": R}, open(os.path.join(AUD, "audit", "adversary_B07.json"), "w", encoding="utf8"),
          ensure_ascii=False, indent=1)
t = open(os.path.join(os.path.dirname(AUD), "paper.md"), encoding="utf8").read()
for r in R:
    if r["exact_quote"]:
        print(r["claim_id"], r["exact_quote"] in t)
