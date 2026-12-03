import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
AUDIT = os.path.dirname(HERE)
P = open(os.path.join(os.path.dirname(AUDIT), 'paper.md'), encoding='utf-8').read()
L = P.split('\n')
l93 = L[92]
i = l93.index('this implies that')
q5 = l93[i:l93.index('mapping to') + len('mapping to') + 2]
assert q5 in P, q5
ev5 = ("From $\\varphi^\\sigma=f\\varphi f^{-1}$ and $\\varphi^\\sigma=\\tau_\\sigma\\varphi\\tau_\\sigma^{-1}$ one gets "
"$f^{-1}\\tau_\\sigma\\,\\varphi\\,\\tau_\\sigma^{-1}f=\\varphi$, i.e. $f^{-1}\\circ\\tau_\\sigma$ commutes with $\\varphi$; "
"$\\tau_\\sigma\\circ f^{-1}$ commutes with $\\varphi$ only if additionally $f^{-1}\\tau_\\sigma$ commutes with $\\varphi^{\\sigma^{-1}}$. "
"Script `checks/C05_commuting_element.py`: (A) exhaustive over $S_4$: 2880 triples with $\\tau\\varphi\\tau^{-1}=f\\varphi f^{-1}$; "
"$\\tau f^{-1}$ fails to commute in 1056, $f^{-1}\\tau$ fails in 0. (B) genuine instance: $k=\\mathbb R$, $K=\\mathbb C$, "
"$\\sigma$ = complex conjugation, $\\tau_\\sigma(z)=\\bar z$, $\\varphi(z)=(z-i)^2+i$ (conjugate of the real map $z^2$ by $z\\mapsto z+i$), "
"$f(z)=z-2i\\in PGL_2(\\mathbb C)$. Output: `phi^sigma == f phi f^-1 : True`, `phi^sigma == tau phi tau^-1 : True`, "
"`tau f^-1 commutes with phi: False  diff = 8*I*x + 8*y + 8 - 4*I`, `f^-1 tau commutes with phi: True`. "
"So the element named in the proof is in general not in $\\mathcal N_\\varphi$; the correct element is $f^{-1}\\circ\\tau_\\sigma$, "
"which is also $\\sigma$-semilinear and maps to $\\sigma$, so Lemma 4 survives with a one-symbol repair.")
R = []


def rv(**k):
    base = dict(outcome="NO_DEFECT_FOUND", error_detected=False, severity=None, category=None,
                defect_location=None, exact_quote=None, missing_hypothesis=None, stated_elsewhere=None,
                counterexample=None, checks=[], alternate_readings=[], new_claim_suggested=None)
    base.update(k)
    R.append(base)


rv(claim_id="C01", confidence=0.8,
   evidence=("The first sentence follows by cases: if $\\mathcal A_\\xi$ is trivial then $\\mathcal N_\\varphi\\cong Gal(K/k_\\xi)$ (Lemma 4), so "
   "$\\mathcal G^D_\\xi=\\mathrm{Spec}\\,k_\\xi$ has a $k_\\xi$-point and Lemma 5 gives a Brauer-Severi model (equivalently [Sil95, Thm 2.1], valid for perfect $k$ by the paper's own remark); "
   "if $\\mathcal A_\\xi$ is non-trivial the l.117-163 argument gives descent to $\\mathbb P^1_{k_\\xi}$, itself a Brauer-Severi curve. "
   "Finite $k_\\xi$ handled at l.109 via [Bre24, Lemma 13]. No defect in the batch-A ingredients (C03, C06, C07); the only slip in Lemma 4's proof (C05) is locally repairable. "
   "The non-trivial-stabiliser branch (C38, C09-C16) is outside this batch; see cross_statement note."),
   passes=dict(restate="For every finite $\\varphi:\\mathbb P^1_K\\to\\mathbb P^1_K$ of degree $d\\ge2$ ($k$ perfect) there exist a Brauer-Severi curve $B/k_\\xi$, $b:B\\to B$ and $j:\\mathbb P^1_K\\cong B_K$ with $j\\varphi=b_Kj$.",
     attack="Boundary: finite $k_\\xi$ (l.109, OK), trivial stabiliser ($\\mathcal G^D=\\mathrm{Spec}\\,k_\\xi$, OK), char p dividing $|\\mathcal A|$ (G^D still DM since A is a finite constant group; Lemma 5 does not need tameness). No counterexample; consistent with Hidalgo's degree-<=2 result and Silverman's.",
     proof_steps="Lemma 4 OK (C05 slip, repairable) | G^D gerbe over k_xi OK (k_xi perfect, surjectivity) | Lemma 5 OK | trivial A => section OK | nontrivial A => P^1 (outside batch, C38)",
     hypothesis_ledger="k perfect: used for gerbe/Galois descent (l.97). d>=2: finiteness of A_phi (l.95). Both used.",
     cross_statement="Lead for C13 (outside batch): l.147 equates $2a+n\\deg q_1-n\\deg q_2=0$ with 'orders of vanishing at 0 and infinity equal'; this quantity is coordinate-dependent and N_phi may swap 0 and infinity (e.g. $\\varphi(z)=z(z^2+b)/(\\bar b z^2+1)$ commutes with $z\\mapsto1/\\bar z$, ord_0=1, ord_inf=-1), so 'orders differ => {0} distinguished' needs an invariant reading; worth a closer look in C13. In that example P^D(R) is non-empty, so no contradiction with the theorem itself."),
   prover_hint="prove", prover_note="Case split on triviality of A_xi; trivial => G^D = Spec k_xi; non-trivial => main argument; not formalizable in Mathlib.")

rv(claim_id="C02", outcome="CANNOT_REVIEW", confidence=0.3,
   evidence="The list of equivalent conditions of Theorem 2 is lost in extraction (l.21-32: only a diagram and a 'where' clause survive). No proof of the equivalence is visible in the manuscript text. The surviving fragment (a model on a Brauer-Severi curve B over $k'$ with $B(k')=\\emptyset$, $j_K$ an isomorphism) is consistent with Lemma 5 / Corollary 6 but the equivalence cannot be reconstructed.",
   passes=dict(restate="Unrecoverable: some condition (1) <=> existence of a model $j:\\mathbb P^1_K\\to B$, $B/k'$ Brauer-Severi with $B(k')=\\emptyset$.",
     attack="Cannot attack an unknown statement.", proof_steps="no proof located", hypothesis_ledger="n/a", cross_statement="n/a"),
   alternate_readings=["(1) xi does not descend to P^1_{k_xi} <=> (2) xi has a model on a pointless BS curve over some k' -- plausible but not verifiable from the text"],
   prover_hint="unclear", prover_note="Statement garbled; do not formalize.")

rv(claim_id="C03", confidence=0.88, checks=["checks/C05_commuting_element.py"],
   evidence="Statement is correct: $\\sigma$ lies in the image iff $\\varphi^\\sigma$ is $PGL_2(K)$-conjugate to $\\varphi$ iff $\\sigma$ fixes $\\xi$ iff $\\sigma\\in Gal(K/k_\\xi)$ (stabiliser of $\\xi$ is open, hence closed, so equals $Gal(K/k_\\xi)$). Forward inclusion (C04) correct (S_4 exhaustive check: 0 failures). The converse (C05) names the wrong element ($\\tau_\\sigma\\circ f^{-1}$ instead of $f^{-1}\\circ\\tau_\\sigma$) -- reported on C05; with the repaired element the lemma holds.",
   passes=dict(restate="Image of $\\mathcal N_\\varphi\\to Gal(K/k)$ equals $Gal(K/k_\\xi)$; kernel is $\\mathcal A_\\varphi$.",
     attack="sigma = id trivially in image. Kernel = K-linear elements of N_phi = A_phi (phi^f=phi <=> f phi = phi f). OK.",
     proof_steps="phi^sigma = tau phi tau^-1 OK | first inclusion OK (C04) | converse: element should be f^-1 tau_sigma; WRONG as written but repairable (C05)",
     hypothesis_ledger="k perfect: K/k Galois. Used implicitly.", cross_statement="Convention l.7 phi^f = f^-1 phi f vs l.93 phi^sigma = f phi f^-1: harmless (f -> f^-1)."),
   prover_hint="prove", prover_note="Converse with g = f^-1 o tau_sigma: f^-1 tau phi tau^-1 f = phi.")

rv(claim_id="C04", confidence=0.95, checks=["checks/C05_commuting_element.py"],
   evidence="$(\\tau f^{-1})\\varphi(\\tau f^{-1})^{-1}=\\tau(f^{-1}\\varphi f)\\tau^{-1}=\\tau\\varphi\\tau^{-1}$ since $f\\varphi=\\varphi f$. Exhaustive check in $S_4$: `C04 identity failures in S4: 0`. $\\tau_\\sigma f^{-1}$ is K-linear because $f$ and $\\tau_\\sigma$ induce the same automorphism sigma of K.",
   passes=dict(restate="In a group: f phi = phi f => tau phi tau^-1 = (tau f^-1) phi (tau f^-1)^-1.", attack="S_4 exhaustive; no failure.",
     proof_steps="single substitution OK", hypothesis_ledger="f phi = phi f used; tau invertible used.", cross_statement="consistent with N_phi definition l.77"),
   prover_hint="prove", prover_note="Group identity: mul_inv_rev, then f^-1 phi f = phi from commutation; `group`/`simp [mul_assoc]`.")

rv(claim_id="C05", outcome="PROOF_DEFECT", error_detected=True, confidence=0.85, severity="minor", category="Algebraic manipulation",
   defect_location="proof of Lemma 4, last sentence (l. 93)", exact_quote=q5, evidence=ev5,
   counterexample="k=R, K=C, tau_sigma(z)=conj(z), phi(z)=(z-i)^2+i, f(z)=z-2i: phi^sigma = f phi f^-1 = tau phi tau^-1, but tau_sigma o f^-1 (z -> conj(z)-2i) does not commute with phi; f^-1 o tau_sigma (z -> conj(z)+2i) does.",
   checks=["checks/C05_commuting_element.py"],
   passes=dict(restate="From phi^sigma = f phi f^-1 and phi^sigma = tau phi tau^-1 the paper infers tau_sigma o f^-1 in N_phi.",
     attack="Group-theoretically false (S_4: 1056/2880 failures) and false in a genuine Galois instance (script part B).",
     proof_steps="tau phi tau^-1 = f phi f^-1 OK | => f^-1 tau commutes with phi OK | => tau f^-1 commutes WRONG",
     hypothesis_ledger="All hypotheses used; the defect is the choice/order of the element.",
     cross_statement="C04 correctly uses tau_sigma o f^-1 when f is in N_phi; in C05 f is a K-linear conjugator and the order must be reversed. Lemma 4 (C03) still true."),
   prover_hint="refute", prover_note="Abstract statement '(tau phi tau^-1 = f phi f^-1) -> tau f^-1 commutes with phi' is false: witness in S_4 or the C-example; the true version uses f^-1 tau.")

rv(claim_id="C06", confidence=0.8,
   evidence="Gerbe property of $\\mathcal G^D_\\xi$ over $k_\\xi$ uses Lemma 4 (surjectivity, valid after the C05 repair) and perfectness of $k_\\xi$ (algebraic over perfect $k$). Sections of $\\mathcal G^D$ <-> splittings $Gal(K/k_\\xi)\\to\\mathcal N_\\varphi$ <-> Galois descent data on $\\mathbb P^1_K$ commuting with phi <-> models over $k_\\xi$ [Brea, Lemma 5]. $\\mathcal P^D\\to\\mathcal G^D$ is representable with fibre $B$ over a section, so $\\mathcal P^D(k_\\xi)\\neq\\emptyset$ iff some model $B$ has a rational point iff $B\\cong\\mathbb P^1_{k_\\xi}$. The bijection 'straightforward to check' is standard descent. No defect.",
   passes=dict(restate="xi has a model on a BS curve over k_xi <=> G^D(k_xi) nonempty; xi has a model on P^1_{k_xi} <=> P^D-stack(k_xi) nonempty.",
     attack="finite k_xi, trivial A (G^D = Spec k_xi), wild A (char p | |A|): constant finite group, still DM; nothing breaks.",
     proof_steps="restriction to tautological section = phi OK | section => model OK | model => section via [Brea, L5] OK (citation) | second (P^D) statement GAP (left implicit, standard)",
     hypothesis_ledger="k perfect used (gerbe, Galois descent). d>=2 used for finiteness of A.",
     cross_statement="Lemma 11 (section 4) is the analogue with the coarse space P_xi; consistent."),
   prover_hint="unclear", prover_note="Galois descent on stacks; not in Mathlib -- informal acceptance.")

rv(claim_id="C07", confidence=0.85,
   evidence="Over finite $k_\\xi$ a finite gerbe has a rational point ([Bre24, Lemma 13], Lang), so Lemma 5 gives a BS model $B/k_\\xi$; BS curves over finite fields are split (Wedderburn; [GS17, Rmk 5.1.6]), so $B\\cong\\mathbb P^1_{k_\\xi}$. Wording 'xi is defined over P^1_{k_xi}' is loose but correct in meaning.",
   passes=dict(restate="k_xi finite => xi descends to P^1_{k_xi}.", attack="F_2, F_3: Br(F_q)=0, no obstruction.",
     proof_steps="G^D(k_xi) nonempty OK (citation) | B(k_xi) nonempty OK | conclusion OK", hypothesis_ledger="k_xi finite used.", cross_statement="consistent with section 4 reuse (l.185)"),
   prover_hint="prove", prover_note="Lang + Wedderburn; citation-level.")

rv(claim_id="C08", confidence=0.85,
   evidence="$\\mathcal P^D(k_\\xi)\\to P^D(k_\\xi)$ gives =>. Conversely, if the Brauer-Severi curve $P^D_\\xi$ has a $k_\\xi$-point it is $\\mathbb P^1_{k_\\xi}$ with infinitely many points ($k_\\xi$ infinite); the birational inverse is defined on a dense open (complement of finitely many geometric points with non-trivial stabiliser), so a rational point there lifts to $\\mathcal P^D(k_\\xi)$, and Lemma 5 applies. $P^D_{\\xi,K}\\cong\\mathbb P^1_K/\\mathcal A_\\varphi\\cong\\mathbb P^1_K$ (Lueroth), so $P^D$ is BS. No defect.",
   passes=dict(restate="For infinite k_xi: xi descends to P^1_{k_xi} <=> P^D_xi(k_xi) nonempty (coarse space).",
     attack="Finite k_xi excluded (handled by C07); infinitude genuinely needed (finitely many bad points could exhaust a finite P^1(k_xi)).",
     proof_steps="coarse space BS OK | generically a scheme OK (faithful action) | lift of rational points OK", hypothesis_ledger="k_xi infinite used; faithfulness used.",
     cross_statement="Consistent with section 4 analogue (l.230)."),
   prover_hint="prove", prover_note="Rational points of P^1 over an infinite field avoid any finite set.")

for r in R:
    if r['exact_quote']:
        assert r['exact_quote'] in P
json.dump({"reviews": R}, open(os.path.join(AUDIT, 'audit', 'adversary_A.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print("ok", repr(q5))
