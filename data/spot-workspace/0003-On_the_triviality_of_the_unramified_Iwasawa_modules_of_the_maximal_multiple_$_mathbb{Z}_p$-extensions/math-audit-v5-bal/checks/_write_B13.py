import json, os
here = os.path.dirname(os.path.abspath(__file__))
audit = os.path.dirname(here)
paper = open(os.path.join(os.path.dirname(audit), "paper.md"), encoding="utf8").read()
q96 = r"Next, we show that \(p\) is unramified in \(k_\infty/k\)."
q96b = r"So, \(P_\infty Q_\infty / k_\infty\) is an unramified extension, which implies that \(p\) is ramified in \(k_\infty/k\)."
q97 = r"This implies that \(\mathfrak{p}_3\) must be inert in \(P_\infty / k\), and therefore \(\mathfrak{p}_3\) cannot be totally inert in \(P_\infty Q_\infty / P_\infty\)."
for q in (q96, q96b, q97):
    assert q in paper, q

r96 = {
    "claim_id": "C96", "outcome": "PROOF_DEFECT", "error_detected": True, "confidence": 0.8,
    "severity": "minor", "category": "Cross-statement inconsistency",
    "defect_location": "proof of Lemma 4.4.4(iii), second part, first sentence (l. 1444)",
    "exact_quote": q96,
    "evidence": (
        "The paragraph announces that it will show $p$ is **unramified** in $k_\\infty/k$, but its own argument ends with "
        "\"So, $P_\\infty Q_\\infty/k_\\infty$ is an unramified extension, which implies that $p$ is ramified in $k_\\infty/k$.\" "
        "The argument proves ramification: every prime above $p$ has non-trivial inertia in $\\mathrm{Gal}(P_\\infty Q_\\infty/k)\\cong\\mathbb{Z}_p^2$ "
        "($\\mathfrak p_2,\\bar{\\mathfrak p}_2,\\mathfrak p_3,\\bar{\\mathfrak p}_3$ ramify in $P_\\infty/k$ by [7, Lemma 3]; $\\mathfrak p_1,\\bar{\\mathfrak p}_1$ in $Q_\\infty/k$), "
        "and that inertia meets $\\mathrm{Gal}(P_\\infty Q_\\infty/k_\\infty)=\\langle Z,xy^{\\pm1+pd}\\rangle/Z$ trivially "
        "(for $\\mathfrak p_1$: inertia lies in $\\langle Z,x\\rangle/Z$ and $\\langle x\\rangle\\cap\\langle xy^{\\pm1+pd}\\rangle=0$ in $G/Z=\\mathbb{Z}_px\\oplus\\mathbb{Z}_py$; for $\\mathfrak p_3$ by (i)), "
        "so it injects into $\\mathrm{Gal}(k_\\infty/k)$ and is non-zero. Ramification is also exactly what Corollary 2.3.3(ii) requires (\"non-split and ramifies in $k_\\infty/k$\") "
        "and what the parallel argument in Sec. 4.3 (l. 1171, \"p is totally ramified in the $\\mathbb{Z}_p$-extension\") establishes. "
        "So the stated goal 'unramified' contradicts both the conclusion reached and the use made of the lemma. The argument is sound for 'ramified'; "
        "the defect is the false assertion. (The statement of Lemma 4.4.4 itself is not in the text layer - it sits in an image - so whether (iii) is also misstated there "
        "could not be checked; if it reads 'unramified' the defect becomes critical.)"),
    "missing_hypothesis": None, "stated_elsewhere": None, "counterexample": None, "checks": [],
    "passes": {
        "restate": "Every prime of k above p (p1,p2,p3 and conjugates) ramifies in k_inf/k, where k_inf <-> <Z, x y^{+-1+pd}>.",
        "attack": "Announced goal is 'unramified', concluded 'ramified'; both cannot hold since the argument exhibits non-trivial inertia injecting into Gal(k_inf/k).",
        "proof_steps": "p2 unram in P/k => P unram outside {p3,p3bar}, p1 split completely (P<->D1,D1bar): contradicts [7, Lemma 3] (cited, not checkable here) OK-cited | p3 symmetric OK | p1,p3 ramify in Q/k OK | p1 inertia in Gal(PQ/P)=<x> meets <xy^{+-1+pd}> trivially => unram in PQ/k_inf OK | p3 by (i) OK | PQ/k_inf unram above p => inertia injects into Gal(k_inf/k), non-zero => ramified OK | opening sentence 'unramified' WRONG",
        "hypothesis_ledger": "Uses <Z,x>=<D1,D1bar>, <Z,y>=<D2,D2bar> (l. 1303), Lemma 4.4.3(ii) for conjugate primes, [7, Lemma 3], part (i). No unused hypothesis.",
        "cross_statement": "Contradicts the paragraph's own conclusion; Corollary 2.3.3(ii) needs 'ramifies'; Sec. 4.3 analogue states 'totally ramified'."},
    "alternate_readings": ["Charitable: 'unramified' is a slip for 'ramified'; under that reading the argument is correct and the claim holds."],
    "prover_hint": "prove",
    "prover_note": "Prove 'ramified' (not 'unramified'): non-zero inertia in Z_p^2 meeting Gal(PQ/k_inf) trivially injects into Gal(k_inf/k).",
    "new_claim_suggested": None}

r97 = {
    "claim_id": "C97", "outcome": "NO_DEFECT_FOUND", "error_detected": False, "confidence": 0.6,
    "severity": None, "category": None, "defect_location": None, "exact_quote": None,
    "evidence": (
        "Load-bearing GAP at l. 1452: \"" + q97 + "\" As written this does not follow. Model the decomposition group of $\\mathfrak p_3$ under the assumption "
        "$D_3=G/Z\\cong\\mathbb{Z}_p^2$ (basis $x,y$), $H=\\mathrm{Gal}(P_\\infty Q_\\infty/P_\\infty)=\\langle x\\rangle$, inertia $I=\\langle x^\\alpha y^\\beta\\rangle$. "
        "Since $k_{\\mathfrak p_3}=\\mathbb{Q}_p$, local CFT forces $D/I$ procyclic ($I$ a direct summand). The display $\\langle D_1,D_{\\bar1},I_3\\rangle\\ne G$ only says $p\\mid\\beta$, "
        "i.e. the residue degree of $\\mathfrak p_3$ in $P_\\infty/k$ is $p^{\\mathrm{ord}\\beta}>1$ and finite ($\\mathfrak p_3$ is ramified in $P_\\infty/k$ by C96). "
        "With $\\alpha$ a unit and $\\beta=p$: $I$ is a direct summand, $I\\cap H=0$, $H\\hookrightarrow D/I\\cong\\mathbb{Z}_p$ - so $\\mathfrak p_3$ is 'inert' in $P_\\infty/k$ AND totally inert "
        "in $P_\\infty Q_\\infty/P_\\infty$, locally consistent (checks/C97_p3_split_step.py: 'I=<(1,p)> direct summand: True ... => p3 TOTALLY INERT in PQ/P'). "
        "Reading 'inert' as 'unramified non-split' would make the step valid but contradicts C96 (p3 ramified in P_inf/k). "
        "**Repair (standard, uses only paper facts):** by Cor 4.1.6 also $(b^2-ac)+(c^2+ab)\\equiv0$, so the $Q_\\infty$-analogue of the display (cf. l. 1303) gives $p\\mid\\alpha$ too; "
        "then $G/\\langle Z,I_3\\rangle\\cong\\mathbb{Z}_p\\oplus\\mathbb{Z}/p^{m}$ ($m\\ge1$) is not procyclic, contradicting $D_3=G/Z$. "
        "Script confirms $\\det\\begin{pmatrix}-c&a\\\\a+b&b+c\\end{pmatrix}=-((a^2+bc)+(c^2+ab))$ ('== ... : True'), so the displayed inequality is right. "
        "Conclusion survives; the written inference is a fillable gap, not a finding."),
    "missing_hypothesis": None, "stated_elsewhere": None, "counterexample": None,
    "checks": ["checks/C97_p3_split_step.py"],
    "passes": {
        "restate": "Under (I)(II)(III), deg k=6, dim A(k)/p=2: p1,p1bar,p2,p2bar split completely in PQ/k_inf; p3,p3bar split in PQ/k_inf; hence an unramified L'/k_inf in PQ with p split completely and J = -1 on Gal(L'/k_inf), contradicting Cor 2.3.3 if X(k~)=0.",
        "attack": "Local model of a Z_p^2-extension of Q_p shows 'inert in P => not totally inert in PQ/P' can fail; conclusion rescued by the Q_inf-side congruence.",
        "proof_steps": "p1..p2bar: decomposition in <Z,x> or <Z,y>, meets Gal(PQ/k_inf) trivially => split completely OK | p3 non-split in PQ/k_inf + non-split in k_inf/k => D3 full OK | display (det = -(sum) = 0 mod p) OK | 'inert in P/k therefore not totally inert in PQ/P' GAP (non sequitur as written, fillable) | contradiction OK given repair | p3bar via 4.4.3(ii) OK | L' exists OK | Cor 2.3.3 hypotheses: mu_p not in k (p splits completely), J=-1 on Gal(k_inf/k) (4.4.4(ii)), primes non-split & ramified (4.4.4(iii), C96 - proof shows ramified) OK | J=-1 on Gal(L'/k_inf), quotient of G/Z, by 4.4.3(ii) OK",
        "hypothesis_ledger": "dim=2 gives Cor 4.1.6 congruences (used in display); (I)-(III) and Leopoldt enter via Cor 2.3.3 and the Z_p^2 structure; p odd used in local CFT and Lemma 2.3.1.",
        "cross_statement": "Relies on Lemma 4.4.4(iii) giving 'ramified' (C96 announces 'unramified' but proves ramified). l. 1299 '(a^2+bc)+(c^2+ab) != 0' (in Z_p) vs l. 1446 '== 0' (mod p): consistent."},
    "alternate_readings": [
        "'inert in P/k' = not totally ramified (true, but the next step does not follow)",
        "'inert in P/k' = unramified non-split (next step valid, but contradicts C96)"],
    "prover_hint": "unclear",
    "prover_note": "Not formalizable (Iwasawa theory); informal repair: use both P- and Q-side congruences so the inertia of p3 is not a direct summand of Z_p^2.",
    "new_claim_suggested": "Step l. 1452: if p3 is non-split in P_inf Q_inf/k then p3 splits in P_inf Q_inf/P_inf (needs the Q_inf-side congruence (b^2-ac)+(c^2+ab) = 0 mod p)."}

json.dump({"reviews": [r96, r97]}, open(os.path.join(audit, "audit", "adversary_B13.json"), "w", encoding="utf8"),
          ensure_ascii=False, indent=1)
print("ok")
