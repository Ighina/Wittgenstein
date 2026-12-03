import json, os
AUD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = open(os.path.join(AUD, '..', 'paper.md'), encoding='utf8').read()


def rv(cid, outcome, err, conf, ev, passes, hint, note, **kw):
    d = dict(claim_id=cid, outcome=outcome, error_detected=err, confidence=conf, severity=None,
             category=None, defect_location=None, exact_quote=None, evidence=ev,
             missing_hypothesis=None, stated_elsewhere=None, counterexample=None,
             checks=["checks/C09_C16_checks.py"], passes=passes, alternate_readings=[],
             prover_hint=hint, prover_note=note, new_claim_suggested=None)
    d.update(kw)
    return d


R = []
R.append(rv("C09", "NO_DEFECT_FOUND", False, 0.95,
 "Symbolic check: $h(x+y)-(h(x)\\oplus_t h(y))=0$, $h(xy)-(h(x)\\odot_t h(y))=0$ with $a\\odot_t b=ab-t(a+b)+t^2+t$, and distributivity of $\\odot_t$ over $\\oplus_t$ holds identically. $h$ is a bijection with inverse $x\\mapsto x-t$; ring structure is transported, zero $t$, unit $1+t$.",
 {"restate": "For t in Z, h(x)=x+t is a bijection Z->Z with h(x+y)=h(x)+_t h(y), h(xy)=h(x).t h(y); (Z,+_t,.t) is a ring.",
  "attack": "t=0, symbolic in t: all identities exact (script output 0).",
  "proof_steps": "no proof given; one-line algebra suffices: OK",
  "hypothesis_ledger": "none needed (l=1 divides any k(k-1)).",
  "cross_statement": "consistent with Def 2.6 at l=1,k=-t: (k^2-k)/l = t^2+t."},
 "prove", "Unfold odot 1 (-t) and ring; bijectivity via inverse x-t."))
R.append(rv("C10", "NO_DEFECT_FOUND", False, 0.97, "$x\\odot_0 y = xy-0+0 = xy$; script output 0.",
 {"restate": "forall x y in Z, x .0 y = x*y", "attack": "symbolic", "proof_steps": "trivial: OK",
  "hypothesis_ledger": "none", "cross_statement": "consistent with C09 at t=0 (h=id)."},
 "prove", "simp [odotT]; ring."))
common_iso = ("(Z,.) and (Z,.t) are isomorphic semigroups via h (C09); thick/syndetic/PS of Def 2.3 are "
              "defined purely from the operation, so they transfer along any semigroup isomorphism: "
              "h(F*x)=h(F).t h(x), h(x^{-1}A)=h(x)^{-1}h(A).")
R.append(rv("C11", "NO_DEFECT_FOUND", False, 0.9,
 "True by transport of structure: given finite $F$, apply thickness of $A$ to $h^{-1}(F)=F-t$ to get $x$ with $(F-t)x\\subseteq A$; then $F\\odot_t (x+t)=h((F-t)x)\\subseteq A+t$. Degenerate but harmless: every $A\\ni 0$ is multiplicatively thick ($F\\cdot 0=\\{0\\}$) and correspondingly every set containing the absorbing element $t$ is $\\odot_t$-thick. The proof's 'L ⊆ A' should read $L\\subseteq \\overline{A}$ (notation only). The statement of Thm 3.1 is not printed in the manuscript (lost in the figure); content taken from proof part 1.",
 {"restate": "forall t, A subset Z: Thick(.)A -> Thick(.t)(A+t).",
  "attack": "A={0}: thick in (Z,.), A+t={t} thick in (Z,.t) since t absorbing. Consistent.",
  "proof_steps": "thick iff contains left ideal of betaZ: OK (closure implicit); h~ isomorphism: OK; h~(L) left ideal inside cl(A+t): OK",
  "hypothesis_ledger": "no hypotheses; only uses h isomorphism.", "cross_statement": common_iso},
 "prove", "Direct elementwise: witness x+t for F, using the h-homomorphism identity."))
R.append(rv("C12", "NO_DEFECT_FOUND", False, 0.9,
 "True by isomorphism: if $\\mathbb Z=\\bigcup_{x\\in F}x^{-1}A$ in $(\\mathbb Z,\\cdot)$ then $\\mathbb Z=\\bigcup_{x\\in F+t}x^{-1}_{\\odot_t}(A+t)$, since $(x+t)\\odot_t(y+t)=xy+t$. (Degenerate fact: multiplicatively syndetic sets must contain 0, as $y=0$ forces $x\\cdot0\\in A$; the transport is still correct.) Proof steps OK reading $L\\cap\\overline A$ for $L\\cap A$.",
 {"restate": "forall t, A: Syndetic(.)A -> Syndetic(.t)(A+t).",
  "attack": "A={0}: syndetic in (Z,.) with F={0}; {t} syndetic in (Z,.t) with F={t}. OK.",
  "proof_steps": "syndetic iff meets every left ideal: OK; h~^{-1}(M) left ideal: OK (h~ iso); M meets cl(A+t): OK",
  "hypothesis_ledger": "none", "cross_statement": common_iso},
 "prove", "Witness set F+t; use (x+t).t(y+t)=xy+t."))
R.append(rv("C13", "NO_DEFECT_FOUND", False, 0.8,
 "Statement of part 3 is never printed (Thm 3.1's statement is missing from the manuscript). Under the natural reading (A multiplicatively PS => A+t PS in (Z,.t)) it is true by the same transport of structure: $\\bigcup_{x\\in F}x^{-1}A$ thick in $(\\mathbb Z,\\cdot)$ maps under $h$ to $\\bigcup_{x\\in F+t}x^{-1}_{\\odot_t}(A+t)$, thick in $(\\mathbb Z,\\odot_t)$ by C11; equivalently $\\tilde h[K(\\beta\\mathbb Z,\\cdot)]=K(\\beta\\mathbb Z,\\odot_t)$. 'Similar' is accurate. The missing statement is a presentation defect, not a mathematical one.",
 {"restate": "(reading) forall t, A: PS(.)A -> PS(.t)(A+t).", "attack": "A={0}: PS; {t}: PS in (Z,.t). OK",
  "proof_steps": "omitted ('similar'): GAP fillable by isomorphism", "hypothesis_ledger": "none",
  "cross_statement": common_iso},
 "prove", "Combine the syndetic-piece transport with C11 for the thick union.",
 alternate_readings=["Part 3 could also be a converse direction of parts 1-2; also true since h is an isomorphism."]))
R.append(rv("C14", "NO_DEFECT_FOUND", False, 0.93,
 "In $(\\mathbb Z,\\oplus_t)$: $x^{-1}A=\\{y: x+y-t\\in A\\}=A-(x-t)$ and $F\\oplus_t x=F+(x-t)$, so thick/syndetic/PS in $(\\mathbb Z,\\oplus_t)$ coincide exactly with the additive notions (reindex $F$ by $F-t$). Hence the claim holds (in fact as an equivalence). The proof via $K(\\beta\\mathbb Z,\\oplus_t)\\subseteq K(\\beta\\mathbb Z,+)$ is also valid (see C15).",
 {"restate": "forall t, A: PS(+_t)A -> PS(+)A.",
  "attack": "t=0 identity; general t: translations reduce definitions to additive ones.",
  "proof_steps": "sufficiency of K inclusion: OK (PS iff member of some p in K, Def 2.3); h ring iso: OK; display: OK (C15)",
  "hypothesis_ledger": "none",
  "cross_statement": "Uses the PS<->K characterisation of Def 2.3 for both semigroups; fine."},
 "prove", "Elementwise: a PS(+_t) witness F gives the PS(+) witness F - t."))
R.append(rv("C15", "NO_DEFECT_FOUND", False, 0.88,
 "$\\tilde h:(\\beta\\mathbb Z,+)\\to(\\beta\\mathbb Z,\\oplus_t)$, $\\tilde h(p)=p+t$, is a continuous bijective homomorphism (extension: $p\\oplus_t q=p+q-t$, so $\\tilde h(p)\\oplus_t\\tilde h(q)=p+q+t=\\tilde h(p+q)$), so it maps the smallest ideal onto the smallest ideal. $K+t\\subseteq K$ because $K$ is an ideal; in fact $K+t=K$ since also $K-t\\subseteq K$. The inclusion is correct (even equality).",
 {"restate": "K(bZ,+_t)=h~[K(bZ,+)]=K(bZ,+)+t subset K(bZ,+).",
  "attack": "no failing instance; equality actually holds.",
  "proof_steps": "h~ iso maps K to K: OK; h~(p)=p+t: OK; K+t subset K (ideal property): OK",
  "hypothesis_ledger": "none", "cross_statement": "consistent with C09 (additive part of h)."},
 "prove", "Isomorphism preserves smallest ideals; K, an ideal, absorbs translation by principal t.",
 checks=[]))
q = "It was proved in [4], that cl(K(βℤ, +)) ∩ K(βℤ, ·) ≠ ∅."
assert q in P
R.append(rv("C16", "COUNTEREXAMPLE", True, 0.85,
 "The derived statement $K(\\beta\\mathbb Z,\\oplus_t)\\cap K(\\beta\\mathbb Z,\\cdot)=\\emptyset$ is true (indeed trivially, see below). But the cited fact in the same paragraph, transposed from $\\beta\\mathbb N$ to $\\beta\\mathbb Z$, is **false**: $0$ is absorbing in $(\\mathbb Z,\\cdot)$, so the principal ultrafilter $\\hat 0$ is a zero of $(\\beta\\mathbb Z,\\cdot)$: $A\\in p\\cdot\\hat0\\iff\\{x: x\\cdot0\\in A\\}\\in p\\iff 0\\in A$, and $A\\in\\hat0\\cdot q\\iff 0^{-1}A\\in q\\iff0\\in A$. Hence $K(\\beta\\mathbb Z,\\cdot)=\\{\\hat0\\}$. Since $K(\\beta\\mathbb Z,+)\\subseteq\\mathbb Z^*=\\beta\\mathbb Z\\setminus\\mathbb Z$, which is closed, $\\hat0\\notin cl K(\\beta\\mathbb Z,+)$, so $cl(K(\\beta\\mathbb Z,+))\\cap K(\\beta\\mathbb Z,\\cdot)=\\emptyset$, contradicting the quoted sentence. The result of [4] is for $\\beta\\mathbb N$. This is load-bearing: Thm 3.3 ('the symmetric version of this result') asserts $cl(K(\\beta\\mathbb Z,+))\\cap K(\\beta\\mathbb Z,\\odot_t)\\neq\\emptyset$, but $K(\\beta\\mathbb Z,\\odot_t)=\\tilde h[\\{\\hat0\\}]=\\{\\hat t\\}$ (script: $t\\odot_t y=t$ identically), a principal ultrafilter, so Thm 3.3 as written fails for every $t$, and its 't = 0 immediate from [4]' step relies on this misquotation. The script also shows $\\mathbb Z^*$ is not closed under $\\odot_t$ (e.g. $t=2$: $1\\odot_2 4=0$; $t=-1$: $(-2)\\odot_{-1}(-2)=0$), so the $\\beta\\mathbb Z^*$ repair used in the proof of Thm 3.3 is not a semigroup either (route to C17/C18).",
 {"restate": "(a) [15]: K(bZ,+) ∩ K(bZ,.)=∅ with Thm 3.2 gives K(bZ,+_t) ∩ K(bZ,.)=∅; (b) cited from [4]: cl K(bZ,+) ∩ K(bZ,.) ≠ ∅.",
  "attack": "Zero element 0^ of (bZ,.) collapses K(bZ,.) to {0^}; (a) true trivially, (b) false.",
  "proof_steps": "(a) from C14/C15 inclusion: OK; (b) citation of [4] on Z: WRONG (holds on N, not on Z)",
  "hypothesis_ledger": "Implicit hypothesis needed for (b): work on N (exclude absorbing 0). The paper never states it for this sentence and explicitly writes βℤ.",
  "cross_statement": "Feeds Thm 3.3 (C17): K(bZ,.t)={t^} principal, disjoint from cl K(bZ,+); C17 false as written."},
 "unclear", "(a) prove: K(+_t)=K(+) and K(.)={0^} is disjoint from Z*; (b) refute with the zero element 0^.",
 severity="critical", category="Misapplied result",
 defect_location="l. 165, citation of [4] right after the corollary",
 exact_quote=q,
 missing_hypothesis="the semigroup must be N (or exclude the absorbing element 0); the cited result of [4] is about βN",
 counterexample="K(βℤ,·)={principal ultrafilter at 0}, which lies outside the closed set βℤ∖ℤ ⊇ cl K(βℤ,+)",
 new_claim_suggested="l. 165: 'cl(K(βℤ,+)) ∩ K(βℤ,·) ≠ ∅' (cited from [4]) as its own claim; false on ℤ."))
json.dump({"reviews": R}, open(os.path.join(AUD, 'audit', 'adversary_a2.json'), 'w', encoding='utf8'),
          ensure_ascii=False, indent=1)
print("ok", len(R))
