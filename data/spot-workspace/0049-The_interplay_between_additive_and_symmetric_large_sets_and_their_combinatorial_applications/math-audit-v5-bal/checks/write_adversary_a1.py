import json, pathlib
BASE = pathlib.Path(__file__).resolve().parent.parent
paper = (BASE.parent / "paper.md").read_text(encoding="utf-8")
S = "checks/C01_C08_symmetric.py"


def nd(cid, conf, restate, attack, steps, ledger, cross, hint, note, alt=None):
    return dict(claim_id=cid, outcome="NO_DEFECT_FOUND", error_detected=False, confidence=conf,
                severity=None, category=None, defect_location=None, exact_quote=None,
                evidence=attack, missing_hypothesis=None, stated_elsewhere=None, counterexample=None,
                checks=[S], passes=dict(restate=restate, attack=attack, proof_steps=steps,
                                        hypothesis_ledger=ledger, cross_statement=cross),
                alternate_readings=alt or [], prover_hint=hint, prover_note=note,
                new_claim_suggested=None)


R = []
R.append(dict(
    claim_id="C01", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.85,
    severity="minor", category="Counterexample",
    defect_location="Definition 2.4, displayed formula (l. 91)",
    exact_quote="e_j(X_1, X_2, \\ldots, X_n) = \\sum_{1 \\leq i_1 \\leq \\cdots \\leq i_j \\leq n} X_{i_1} X_{i_2} \\cdots X_{i_j} = \\sum_{\\emptyset \\ne G \\subseteq \\{1, \\ldots, n\\}} \\prod_{s \\in G} X_s",
    evidence=("Both displayed expressions are wrong as a definition of $e_j$, and they are not equal to each other. "
              "The middle sum with $\\le$ is the complete homogeneous polynomial $h_j$. The right sum ranges over all nonempty $G$ "
              "with no condition $|G|=j$, so it does not depend on $j$. Script: n=2, j=1: le-form $X_1+X_2$, subset-form $X_1X_2+X_1+X_2$; "
              "n=2, j=2: le-form $X_1^2+X_1X_2+X_2^2$, while the standard $e_2=X_1X_2$. For every (n,j) with n>=2, le==subset and subset==std are False, "
              "and le==std holds only at j=1. The correct definition needs strict $i_1<\\dots<i_j$ and $|G|=j$. "
              "Everything downstream (l. 94, l. 103, Def 2.5) holds only with the standard $e_j$, so the defect is local to the definition. "
              "As printed, though, it makes l. 94 false: the script gives C02 False for n>=2 under the $\\le$ reading."),
    missing_hypothesis=None, stated_elsewhere=None,
    counterexample="n=2, j=1: sum_{i_1} X_{i_1} = X_1+X_2, but the sum over nonempty G of prod_{s in G} X_s = X_1+X_2+X_1X_2 (at X=(1,1): 2 vs 3)",
    checks=[S],
    passes=dict(
        restate="Definition: for 1<=j<=n, e_j(X) = sum_{1<=i_1<=...<=i_j<=n} X_{i_1}...X_{i_j} = sum_{nonempty G subseteq [n]} prod_{s in G} X_s.",
        attack="n=2 already separates the three expressions (standard e_j, the le-sum, the all-subset sum); see the script.",
        proof_steps="No proof is given; the formula is asserted as a definition. Equality 1: WRONG (<= should be <). Equality 2: WRONG (|G|=j is missing).",
        hypothesis_ledger="none",
        cross_statement="l. 94, l. 103 and Def 2.5 (second line) agree only with the standard e_j, so they contradict the literal definition."),
    alternate_readings=["Charitable reading: strict inequalities and |G|=j. Under it the definition is the standard e_j and the downstream identities hold. "
                        "Under the literal reading the two right-hand sides differ, so no reading makes the printed chain of equalities true."],
    prover_hint="refute",
    prover_note="Refute the equality of the le-sum and the all-nonempty-subset sum at n=2, j=1, X=(1,1): 2 vs 3.",
    new_claim_suggested=None))

R.append(nd("C02", 0.93,
            "For all a_1..a_n (in any commutative ring), prod_{j=1}^n (a_j+1) = sum_{j=1}^n e_j(a) + 1, with e_j standard.",
            "Symbolic expansion for n=1..5 confirms the identity with the standard e_j. Under the literal <= definition of l. 91 it fails for n>=2 (that defect is reported on C01).",
            "Expanding the product over subsets gives sum_G prod_{s in G} a_s = 1 + sum_{j>=1} e_j: OK.",
            "no hypotheses",
            "Depends on C01's definition being read as the standard e_j.",
            "prove", "Use Finset.prod_add_one / prod_one_add over subsets, then group by card."))

R.append(nd("C03", 0.92,
            "For l != 0 (k arbitrary) and a_1..a_n, c in Q: prod_j (l a_j + k) = l c + k iff c = sum_{j=1}^n l^{j-1}k^{n-j} e_j(a) + (k^n-k)/l.",
            "Symbolic check for n=1..5: prod(l a_j+k) - (l c + k) simplifies to 0 for the given c. n=1 gives c = a_1, which is fine. k=0 also works, so the hypothesis k != 0 is not needed.",
            "prod(l a_j+k) = sum_{j=0}^n l^j k^{n-j} e_j = k^n + l*sum_{j>=1} l^{j-1}k^{n-j}e_j. Subtracting k and dividing by l != 0 gives the claim: OK. The 'iff' holds because x -> lx+k is injective.",
            "l != 0 is used for the division; k != 0 is never used (redundant).",
            "Uses the standard e_j (see C01).",
            "prove", "Over Q: expand with Finset.prod_add, group by card, then field_simp using l != 0."))

R.append(dict(
    claim_id="C04", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.6,
    severity="minor", category="Counterexample",
    defect_location="Section 2.2, l. 106",
    exact_quote="If \\(k, l \\in \\mathbb{N}\\), then \\(c \\in \\mathbb{Z}\\) if and only if \\(l \\mid k(k-1)\\).",
    evidence=("By l. 103, for integer $a_j$, $c$ is an integer plus $(k^n-k)/l$, so $c\\in\\mathbb Z$ iff $l \\mid k^n-k$. "
              "Since $k(k-1) \\mid k^n-k$ for $n\\ge 2$, the 'if' direction holds, but 'only if' fails at any fixed $n\\ne 2$. "
              "Witness: $n=3$, $k=2$, $l=3$, $a=(0,0,0)$: $\\prod(la_j+k)=8=3\\cdot 2+2$, so $c=2\\in\\mathbb Z$, yet $3\\nmid k(k-1)=2$. "
              "For $n=1$, $c=a_1$ is always an integer. Script: 27 mismatches for n<=4 and k,l<=7, none of them with n=2. "
              "The statement is true if read as 'c is an integer for every n', since n=2 forces l | k(k-1), and that is what Def. 2.6 needs. "
              "This alternate reading is why the confidence is only 0.6."),
    missing_hypothesis=None, stated_elsewhere=None,
    counterexample="n=3, k=2, l=3, a_1=a_2=a_3=0: c = (8-2)/3 = 2 is an integer but 3 does not divide 2",
    checks=[S],
    passes=dict(
        restate="For k,l in N, integers a_1..a_n, and c defined by l. 103: c in Z iff l | k(k-1).",
        attack="The exact criterion is l | k^n-k. An exhaustive small search finds mismatches with l | k(k-1) for n=1, 3 and 4.",
        proof_steps="No proof is given. 'If' direction: OK (k(k-1) | k^n-k). 'Only if' direction: WRONG at fixed n != 2.",
        hypothesis_ledger="The hypothesis k,l in N is used only to exclude l=0. The 'if' direction does not need it.",
        cross_statement="Def 2.5 is stated for all l,k != 0 without the divisibility condition, so G_{l,k} can be rational, which is consistent. In Def 2.6 (n=2), l | k(k-1) is exactly the right criterion."),
    alternate_readings=["Fixed n (literal reading): false for n=1 and n>=3.",
                        "For all n (and all a) simultaneously: true, since n=2 forces l | k(k-1) and k(k-1) | k^n-k gives the converse.",
                        "n=2 only: true (this is C07)."],
    prover_hint="refute",
    prover_note="Under the fixed-n reading, n=3, k=2, l=3, a=0 refutes it. Under the forall-n reading, prove it via n=2 and k^n-k = k(k-1)(1+...+k^{n-2}).",
    new_claim_suggested=None))

R.append(nd("C05", 0.92,
            "For l,k != 0: sum_{j=1}^n l^{j-1}k^{n-j}e_j(X) + (k^n-k)/l = sum_{nonempty G} l^{|G|-1}k^{n-|G|} prod_{s in G} X_s + (k^n-k)/l.",
            "Symbolic check for n=1..5 with the standard e_j: the two forms are equal. The identity is a regrouping by |G|=j.",
            "Regrouping the sum by cardinality: OK.",
            "l != 0 is needed for the constant term.",
            "Agrees with the standard e_j, not with the literal l. 91 (see C01). Line 107 says G_{l,k} 'is precisely the same as the value of c in Definition 2.4', but c is defined at l. 103, not in Def 2.4. That is only a reference slip.",
            "prove", "Use Finset.sum_powerset regrouped by card (powersetCard)."))

R.append(nd("C06", 0.95,
            "For l != 0 and any a,b,k: (1/l)[(la+k)(lb+k) - k] = lab + k(a+b) + (k^2-k)/l, and this c satisfies (la+k)(lb+k) = lc + k.",
            "Sympy simplifies the difference to 0. When l | k(k-1), the right-hand side is an integer.",
            "Expand and divide: OK.",
            "l != 0 is needed for the division; l | k(k-1) is used only for integrality.",
            "Consistent with C03 at n=2.",
            "prove", "field_simp; ring over Q, or over Z with Int.ediv and the divisibility hypothesis."))

R.append(nd("C07", 0.92,
            "For integers l != 0, k, a, b: the c with (la+k)(lb+k) = lc + k is an integer iff l | k^2-k.",
            "c = lab + k(a+b) + (k^2-k)/l, and the first two terms are integers. Brute force over l,k in [-6,6] and a,b in [-3,3] finds no mismatch.",
            "OK: c - (k^2-k)/l is an integer.",
            "l != 0.",
            "This is the n=2 case of C04, where the criterion is correct.",
            "prove", "c is an integer iff l | (la+k)(lb+k) - k = l(lab+k(a+b)) + (k^2-k); use dvd_add_right."))

R.append(dict(
    claim_id="C08", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.95,
    severity="minor", category="Counterexample",
    defect_location="Section 2.2, l. 133",
    exact_quote="It is easy to verify that \\( (\\mathbb{Z}, \\odot_{l, k}) \\) is an abelian group when \\( l \\mid k(k-1) \\).",
    evidence=("The map $\\varphi(a)=la+k$ is injective and satisfies $\\varphi(a\\odot_{l,k}b)=\\varphi(a)\\varphi(b)$, so $(\\mathbb Z,\\odot_{l,k})$ embeds in the multiplicative monoid $(\\mathbb Z,\\cdot)$. "
              "That monoid has only the units $\\pm1$, so at most two elements can be invertible. "
              "The structure is therefore a commutative semigroup, a monoid exactly when $l\\mid k-1$ (identity $(1-k)/l$), and never a group. "
              "Witness: $l=1$, $k=0$ (the hypothesis $1\\mid 0$ holds) gives ordinary multiplication, where 2 has no inverse. "
              "With $l=2$, $k=0$, $a\\odot b=2ab$ has no identity at all. "
              "Script: for (l,k) in {(1,0),(1,1),(1,-3),(2,1),(2,3),(3,1)}, almost every element of [-5,5] has no inverse in [-200,200]. "
              "In particular the paper's own group $(\\mathbb Z,\\odot_{1,t})$ is isomorphic via $h$ to $(\\mathbb Z,\\cdot)$, as l. 137 says, so it is not a group either. "
              "The later theory uses only the semigroup structure (largeness in semigroups, $\\beta S$), and the ring claim at l. 137 is correct, so the severity is minor."),
    missing_hypothesis=None, stated_elsewhere=None,
    counterexample="l=1, k=0: a odot b = ab; the element 2 has no inverse",
    checks=[S],
    passes=dict(
        restate="For integers l != 0, k with l | k(k-1), (Z, odot_{l,k}) is an abelian group.",
        attack="Embed into (Z,*) via la+k; the only units are +-1; explicit witness l=1, k=0.",
        proof_steps="No proof is given ('easy to verify'). Closure, associativity and commutativity: OK. Identity: GAP, it exists iff l | k-1. Inverses: WRONG.",
        hypothesis_ledger="l | k(k-1) gives closure only.",
        cross_statement="Contradicts l. 137: h : (Z,+,*) -> (Z,oplus_t,odot_t) is a ring isomorphism, so (Z,odot_t) is isomorphic to (Z,*), which is not a group. The phrase 'the group (Z, odot_{1,t})' (l. 133) is wrong for the same reason."),
    alternate_readings=["If 'group' means semigroup or monoid: it is always a commutative semigroup, and a monoid iff l | k-1."],
    prover_hint="refute",
    prover_note="Take l=1, k=0: no integer y has 2*y = 1, so 'every element has an inverse' fails.",
    new_claim_suggested=None))

for r in R:
    if r["exact_quote"]:
        assert r["exact_quote"] in paper, r["claim_id"]
out = BASE / "audit" / "adversary_a1.json"
out.write_text(json.dumps({"reviews": R}, indent=1, ensure_ascii=False), encoding="utf-8")
print("ok", len(R), out)
