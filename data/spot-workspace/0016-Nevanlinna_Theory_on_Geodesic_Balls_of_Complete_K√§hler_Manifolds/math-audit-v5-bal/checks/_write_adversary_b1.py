import json, os
AD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
paper = open(json.load(open(os.path.join(AD, "audit", "run.json"), encoding="utf-8"))["paper_path"], encoding="utf-8").read()
q3 = r"This condition forces \( L \) to be a univalent function."
q4 = r"Since $L$ is univalent, then $D^{\mathscr{S}}(r)$ is simply connected for all $r > 0$."
q5 = r"then $C^{\mathscr{S}}(r)$ (for $r > 0$) is a closed curve contained properly in $S$ whenever $C^{\mathscr{S}}(r) \cap S \neq \emptyset$."
q6 = r"$C^{\mathscr{S}}(r)$ is a simple closed curve in $S$ for $0 < r < R^{\mathscr{S}}$"
for q in (q3, q4, q5, q6):
    assert q in paper, q
P1 = "checks/C04_C06_punctured_plane.py"


def nd(cid, conf, restate, attack, steps, ledger, cross, hint, note):
    return {"claim_id": cid, "outcome": "NO_DEFECT_FOUND", "error_detected": False, "confidence": conf,
            "severity": None, "category": None, "defect_location": None, "exact_quote": None,
            "evidence": attack, "missing_hypothesis": None, "stated_elsewhere": None,
            "counterexample": None, "checks": [],
            "passes": {"restate": restate, "attack": attack, "proof_steps": steps,
                       "hypothesis_ledger": ledger, "cross_statement": cross},
            "alternate_readings": [], "prover_hint": hint, "prover_note": note, "new_claim_suggested": None}


R = []
R.append(nd("C01", 0.9,
  "Every noncompact (open) Riemann surface $S$ carries a holomorphic 1-form $\\mathscr S$ with no zeros and zero period over every smooth simple closed curve.",
  "This is the Gunning–Narasimhan theorem (1967): every open Riemann surface admits a holomorphic immersion $F:S\\to\\mathbb C$; $\\mathscr S=dF$ is exact (so (b), indeed every closed-curve period vanishes) and nowhere zero (so (a)). Fails for compact $S$ (no nonconstant holomorphic function), which the hypothesis excludes. Citation faithful.",
  "Cited, no proof: OK.", "Noncompactness is essential (used by the cited theorem).",
  "Consistent with Remark 2.2 (L well defined by (b)).", "unclear",
  "Citation of Gunning–Narasimhan; not formalisable in Mathlib, so accept as cited."))
R.append(nd("C02", 0.93,
  "With $L(x)=\\int_o^x\\mathscr S$: $L(o)=0$ and in a chart $L'(o)=\\phi(o)\\neq0$, so $o$ is a simple zero.",
  "Trivial: $dL=\\mathscr S$, which has no zero by (a). No counterexample possible.",
  "L(o)=0 (definition) OK; L'=phi≠0 by (a) OK.", "(a) used; (b) used for well-definedness of L.",
  "Consistent with C01.", "prove", "In a chart, HasDerivAt L phi(o) with phi(o)≠0 and L(o)=0 gives a simple zero."))
R.append({"claim_id": "C03", "outcome": "COUNTEREXAMPLE", "error_detected": True, "confidence": 0.95,
  "severity": "critical", "category": "Counterexample",
  "defect_location": "§2, paragraph after Remark 2.2 (l. 206)", "exact_quote": q3,
  "evidence": "Take $S=\\mathbb C\\setminus\\{1/2,1\\}$, $\\mathscr S=(2z-1)\\,dz$, $o=0$. Then (a) holds ($2z-1$ vanishes only at $1/2\\notin S$), (b) holds ($\\mathscr S=d(z^2-z)$ is exact), and $L(z)=z^2-z$ vanishes on $S$ only at $z=0$ (the other root $1\\notin S$). But $L(1/4)=L(3/4)=-3/16$, so $L$ is not univalent. Second witness: $S=\\{|\\operatorname{Im}z|<2\\pi\\}$, $L=e^z-1$ (zeros $2\\pi i k$, only $k=0$ in $S$), $L(1+i)=L(1+i-2\\pi i)$. Script output:\n```\nL = z**2 - z\nzeros of phi: [1/2] (removed from S)\nzeros of L: [0, 1] -> only 0 lies in S\nL(1/4)= -3/16  L(3/4)= -3/16  equal: True\nstrip witness: |Im q|= 5.2832 <2pi; (0.4687+2.2874j) (0.4687+2.2874j)\n```\nThe first witness is even $\\mathscr S$-exhausted (parabolic, Def. 2.5(i)): the closure in $S$ of $\\{|z^2-z|<r\\}$ is $\\{|z^2-z|\\le r\\}\\setminus\\{1/2,1\\}\\subset D(r')$ for $r'>r$, and the union is $S$. So no hypothesis stated in the paper rescues univalence. A unique zero gives no injectivity: injectivity of $L$ needs $L(x)=c$ to have one solution for every $c$, not only for $c=0$. Downstream: Lemma 2.11's $g_r=(1/\\pi)\\log(r/|\\hat x|)$ fails on this example, since $D(r)$ for $r<1/4$ has a second component (a punctured disc about $1$) on which that function is positive, while the true Green function with pole $o$ vanishes there.",
  "missing_hypothesis": "L is injective (or, as the later arguments need, L is a biholomorphism of S onto a disc {|w|<R^S} or onto C)",
  "stated_elsewhere": None,
  "counterexample": "S = C\\{1/2,1}, Sform = (2z-1)dz, o = 0: L(z)=z^2-z, L=0 only at 0 in S, L(1/4)=L(3/4)=-3/16.",
  "checks": ["checks/C03_univalence.py"],
  "passes": {"restate": "If $\\mathscr S$ satisfies (a), (b) and $L^{-1}(0)=\\{o\\}$, then $L:S\\to\\mathbb C$ is injective.",
             "attack": "Planar domains with a polynomial/exponential primitive whose extra zeros are removed: refuted (see evidence).",
             "proof_steps": "No proof given; the asserted implication is WRONG.",
             "hypothesis_ledger": "(a), (b), unique zero: all satisfied by the witness; even the exhaustion condition of Def 2.5–2.6 holds.",
             "cross_statement": "C04 (simple connectivity), C05/C06 (C(r) a simple closed curve) and Lemma 2.11 (Green function) rely on univalence; the paper never adds it as a hypothesis (Def 2.3 lists only (a), (b), unique zero)."},
  "alternate_readings": ["'univalent' = locally injective: then true by (a) alone, but this reading makes the condition L^{-1}(0)={o} irrelevant and does not support C04; false under the standard reading 'injective'."],
  "prover_hint": "refute", "prover_note": "Witness U = C \\ {1/2,1}, L z = z^2 - z: L' ≠ 0 on U, L z = 0 → z = 0 on U, L(1/4)=L(3/4).",
  "new_claim_suggested": None})
R.append({"claim_id": "C04", "outcome": "COUNTEREXAMPLE", "error_detected": True, "confidence": 0.9,
  "severity": "minor", "category": "Counterexample",
  "defect_location": "§2 after Definition 2.4 (l. 220)", "exact_quote": q4,
  "evidence": "Even with $L$ univalent the claim fails. $S=\\mathbb C\\setminus\\{1\\}$, $\\mathscr S=dz$, $o=0$, $L(z)=z$ (injective, zero only at $0$; and an exhaustion form, Def 2.5(i), since $\\overline{D(r)}^S=\\{|z|\\le r\\}\\setminus\\{1\\}\\subset D(r')$). For $r>1$, $D(r)=\\{|z|<r\\}\\setminus\\{1\\}$ is not simply connected: the loop $|z-1|=0.1$ lies in $D(2)$ and has winding number 1 about the puncture. Script: `loop stays in D(2): True  avoids 1: True; winding about puncture 1: 1.0`. Univalence gives $D(r)\\cong L(S)\\cap\\{|w|<r\\}$, which is simply connected only if $L(S)$ is suitably nice (e.g. a disc or $\\mathbb C$); the paper never assumes this. Without univalence (C03 is false) $D(r)$ can even be disconnected: $S=\\mathbb C\\setminus\\{1/2,1\\}$, $L=z^2-z$, $r=0.1$ gives 2 components. Severity minor: simple connectivity of $D(r)$ is not invoked anywhere else in the paper, though the same gap affects C05/C06.",
  "missing_hypothesis": "L(S) is a disc {|w|<R} or C (equivalently L maps S biholomorphically onto a round disc centred at 0)",
  "stated_elsewhere": None,
  "counterexample": "S = C\\{1}, Sform = dz, o=0, r=2: D(2) = {|z|<2}\\{1} is not simply connected.",
  "checks": [P1],
  "passes": {"restate": "For every $r>0$, $D(r)=\\{x\\in S:|\\hat x|<r\\}$ is simply connected (given $L$ univalent).",
             "attack": "Punctured plane with univalent L: refuted.",
             "proof_steps": "'L univalent ⇒ D(r) simply connected': WRONG; D(r)≅L(S)∩disc.",
             "hypothesis_ledger": "Univalence (from C03, itself false) used; it is insufficient.",
             "cross_statement": "Depends on C03, which is refuted; fails independently of it."},
  "alternate_readings": [],
  "prover_hint": "refute", "prover_note": "Planar model U = C \\ {1}, L = id; D(2) = ball 0 2 \\ {1} is not simply connected (loop around 1).",
  "new_claim_suggested": None})
R.append({"claim_id": "C05", "outcome": "COUNTEREXAMPLE", "error_detected": True, "confidence": 0.88,
  "severity": "critical", "category": "Counterexample",
  "defect_location": "§2 after Definition 2.6 (l. 232)", "exact_quote": q5,
  "evidence": "$S=\\mathbb C\\setminus\\{1\\}$, $\\mathscr S=dz$, $o=0$ is $\\mathscr S$-exhausted (Def 2.5(i), see C04) with $L$ univalent. $C(1)=\\{|z|=1\\}\\setminus\\{1\\}$ is nonempty but not compact, hence not a closed curve. Similarly $S=\\mathbb C\\setminus[1,\\infty)$, $\\mathscr S=dz$: $C(r)$ for every $r>1$ is an open arc. (Without univalence, $S=\\mathbb C\\setminus\\{1/2,1\\}$, $L=z^2-z$: $C(r)$ for $r<1/4$ is two disjoint curves, one a punctured circle.) The exhaustion condition (i) constrains closures inside $S$ only and does not make $D(r)$ relatively compact. Load-bearing: Lemmas 2.11/2.12 treat $D(r)$ as a relatively compact domain bounded by the curve $C(r)$; for the slit example $D(r)$, $r>1$, has the slit as part of its boundary in $\\mathbb C$, and $(1/\\pi)\\log(r/|z|)$ is not the Dirichlet Green function there.",
  "missing_hypothesis": "D^S(r) is relatively compact in S for 0<r<R^S (e.g. L maps S biholomorphically onto {|w|<R^S})",
  "stated_elsewhere": None,
  "counterexample": "S = C\\{1}, Sform = dz, o=0, r=1: C(1) = unit circle minus the point 1.",
  "checks": [P1],
  "passes": {"restate": "If $S$ is $\\mathscr S$-exhausted and $r>0$ with $C(r)\\neq\\emptyset$, then $C(r)$ is a closed curve, properly contained in $S$.",
             "attack": "Punctured plane and slit plane with dz: both exhausted per Def 2.5(i) and give non-closed C(r).",
             "proof_steps": "Asserted without proof: WRONG.",
             "hypothesis_ledger": "Exhaustion (Def 2.5–2.6) satisfied by the witness; insufficient.",
             "cross_statement": "Feeds C06, Lemma 2.11 (Dirichlet data on C(r)), Lemma 2.12 (harmonic measure on C(r))."},
  "alternate_readings": ["'closed' = closed subset of S: then true (level set of a continuous function) but trivial, and 'curve' still fails for the non-univalent witness; the paper's use (boundary curve carrying harmonic measure) needs compactness."],
  "prover_hint": "refute", "prover_note": "U = C \\ {1}, L = id, r = 1: {z ∈ U | ‖z‖ = 1} is not compact (e^{it} → 1 ∉ U).",
  "new_claim_suggested": None})
R.append({"claim_id": "C06", "outcome": "COUNTEREXAMPLE", "error_detected": True, "confidence": 0.88,
  "severity": "critical", "category": "Counterexample",
  "defect_location": "§2 after Definition 2.7 (l. 240)", "exact_quote": q6,
  "evidence": "$0<R^{\\mathscr S}\\le\\infty$ is fine ($L$ is open with $L(o)=0$, so $C(r)\\neq\\emptyset$ for small $r$). The second half fails: for $S=\\mathbb C\\setminus\\{1\\}$, $\\mathscr S=dz$, $R^{\\mathscr S}=\\infty$ and $C(1)$ is a circle minus a point, not a simple closed curve; for $S=\\mathbb C\\setminus[1,\\infty)$, $C(r)$ is an open arc for every $r\\in(1,\\infty)$; for $S=\\mathbb C\\setminus\\{1/2,1\\}$, $\\mathscr S=(2z-1)dz$ (also exhausted, $R=\\infty$), $C(r)$ has two components for $0<r<1/4$ and $C(1/4)$ is a lemniscate minus the point $1/2$. 'From the definition' does not give it: Defs 2.5–2.7 impose nothing on the shape of $L(S)$.",
  "missing_hypothesis": "L maps S biholomorphically onto the disc {|w|<R^S} (or onto C when R^S = ∞)",
  "stated_elsewhere": None,
  "counterexample": "S = C\\[1,∞), Sform = dz, o = 0, R^S = ∞, r = 2: C(2) = circle of radius 2 minus the point 2, an open arc.",
  "checks": [P1],
  "passes": {"restate": "For an $\\mathscr S$-exhausted $S$: $0<R^{\\mathscr S}\\le\\infty$, and for all $0<r<R^{\\mathscr S}$, $C(r)$ is a simple closed curve (homeomorphic to $S^1$).",
             "attack": "Planar subdomains of C with dz: refuted.",
             "proof_steps": "R>0: OK (open mapping). C(r) simple closed: WRONG (no argument; false).",
             "hypothesis_ledger": "Exhaustion used, insufficient; needs L(S) a round disc about 0.",
             "cross_statement": "Lemmas 2.11–2.12 integrate over C(r) as the boundary of a relatively compact D(r); the defect propagates to them unless the extra hypothesis is added."},
  "alternate_readings": [],
  "prover_hint": "refute", "prover_note": "Planar witness U = C \\ {1}, L = id, r = 1 (R = ∞): {‖z‖=1}∩U is not homeomorphic to a circle (not compact).",
  "new_claim_suggested": None})
c7 = nd("C07", 0.75,
  "For an $\\mathscr S$-exhausted $S$ with radius $R$ and a strictly increasing sequence of positive integers $r_n\\to R$, $\\{D(r_n)\\}$ exhausts $S$.",
  "Literal reading: if $R<\\infty$ (e.g. Example 2.10, $R=1$) no strictly increasing integer sequence converges to $R$, so the statement is vacuous; if $R=\\infty$ it is Def 2.5 restricted to integer radii. So the statement is true but empty for finite radius; 'positive integers' is evidently a slip for 'positive numbers'. Under that intended reading it is also true: $L$ is open, so $|L|<R$ on $S$ (a point with $|L|=R$ would have neighbours with $|L|>R$, i.e. $C(r)\\neq\\emptyset$ for some $r>R$), hence $\\bigcup D(r_n)=S$, and $\\overline{D(r_n)}^S\\subset\\{|\\hat x|\\le r_n\\}\\subset D(r_{n+1})$ gives condition (i). Neither reading yields a false statement, so no finding; wording noted for the formaliser.",
  "No proof; 'direct consequence of Defs 2.6, 2.7': OK for R=∞; for R<∞ needs the open-mapping argument above (fillable GAP).",
  "Exhaustion used for R=∞; for finite R only openness of L.",
  "Consistent with Example 2.10 only under the 'positive numbers' reading (radius 1 has no integer approximants).",
  "prove", "Literal statement: for R<∞ vacuous (no strictly increasing ℕ-sequence tends to a finite limit); for R=∞ apply Def 2.5.")
c7["alternate_readings"] = ["literal 'positive integers': true, vacuous when R<∞",
                            "intended 'positive reals': true via open mapping (|L|<R on S)"]
R.append(c7)
R.append(nd("C08", 0.92,
  "$\\mathbb C$ with $\\mathscr S=dz$, $o=0$: (a), (b), unique zero hold, $\\hat z=z$, $D(r)$ = open disc, $C(r)$ = circle, exhausted (parabolic), radius $\\infty$.",
  "$L(z)=z$; $dz$ has no zeros and is exact; $L=0$ iff $z=0$; $\\overline{D(r)}=\\{|z|\\le r\\}\\subset D(r')$ for $r'>r$ and the union is $\\mathbb C$, so Def 2.5(i); $C(r)\\neq\\emptyset$ for all $r$, so $R=\\infty$. Nothing to break.",
  "Direct verification: OK.", "No hypotheses.", "Consistent with Defs 2.3–2.7.",
  "prove", "L = id on C; closed ball ⊆ open ball of larger radius; sphere nonempty for every r>0."))
out = os.path.join(AD, "audit", "adversary_b1.json")
json.dump({"reviews": R}, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok", len(R), out)
