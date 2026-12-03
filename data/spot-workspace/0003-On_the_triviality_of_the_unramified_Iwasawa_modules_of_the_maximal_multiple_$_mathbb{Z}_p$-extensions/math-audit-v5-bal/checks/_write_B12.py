import json, os
R = []


def rev(**k):
    base = dict(outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.8, severity=None,
                category=None, defect_location=None, exact_quote=None, evidence="",
                missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[],
                passes={}, alternate_readings=[], prover_hint="prove", prover_note="",
                new_claim_suggested=None)
    base.update(k)
    R.append(base)


rev(claim_id="C88", confidence=0.6,
    evidence=(
        "Coordinates $(\\gamma,x,y,z)$, $J(\\gamma)=\\gamma x^{a-b-c}y^{a+b-c}z^{a+b+c}$ (recomputed as $\\sigma^3(\\gamma)$). "
        "With $H'=\\langle J(\\gamma)\\gamma, xy^{-1}z, xy\\rangle$ everything in C88 holds: $H'$ is $J$-stable, $J=-1$ on $\\mathbb Z_p^4/H'$, "
        "$H'$ is saturated (minor $(\\gamma,x,y)=4$, a unit), and $H'$ lies in the $k_m$-group since $w-2h_1-c\\,h_2=(0,-(a+b),a+b,a+b)$. "
        "Total ramification in $k_m$ (hence in the first layer) gives total ramification in the $\\mathbb Z_p$-extension; "
        "$L'_m\\cap k_\\infty=k_m$ because $L'_m/k_m$ is unramified and $k_\\infty/k_m$ totally ramified at p, so $\\mathrm{Gal}(L'/k_\\infty)\\cong\\mathrm{Gal}(L'_m/k_m)\\neq1$ with $J=-1$; "
        "Cor 2.3.3 hypotheses (split in k, non-split and ramified, $k_\\infty/k^+$ Galois, $\\mu_p\\not\\subset k$) hold.\n\n"
        "**Cross-statement defect, located in C87 / (4.5), not in this step:** the equality "
        "$\\langle \\gamma x^{a-c}, xy^{-1}z, xy\\rangle = \\langle J(\\gamma)\\gamma, xy^{-1}z, xy\\rangle$ is false unless $a+b=0$ exactly in $\\mathbb Z_p$ "
        "(excluded: $m=\\mathrm{ord}_p(a+b)$ is finite). checks/C88_k_inf.py: `J(gamma)gamma in H ? []`, `same with b=-a: [{l0: 2, l1: c, l2: 0}]`, "
        "`J(h1)+h1 in H (needed for J=-1 on quotient)? []`. With the left-hand group $H$, $J(H)\\neq H$, so that $k_\\infty$ is not Galois over $k^+$ and 'J acts as -1' fails. "
        "C88 is correct under the right-hand ($J(\\gamma)\\gamma$) presentation, which is the one its argument uses. Make sure C87 is refuted."),
    checks=["checks/C88_k_inf.py"],
    passes={
        "restate": "For k_inf <-> H' = <J(gamma)gamma, xy^-1 z, xy>: J=-1 on Gal(k_inf/k), k_m in k_inf, p totally ramified in k_inf/k; then J=-1 on Gal(L'/k_inf) contradicts Cor 2.3.3 if X(k~)=0.",
        "attack": "Tested (4.5) symbolically: the two presentations differ unless a+b=0; the J(gamma)gamma one is the correct one.",
        "proof_steps": "J=-1 on Gal(k_inf/k): OK under H' / WRONG under H; k_m in k_inf: OK; totally ramified: OK; X'(k_inf)->>Gal(L'/k_inf): OK; J=-1 on Gal(L'/k_inf): OK via L'_m cap k_inf = k_m (implicit, standard).",
        "hypothesis_ledger": "Cor 2.3.3 needs p split in k (A2), primes above p non-split and ramified (total ramification), k_inf/k^+ Galois (J-stability of H'), mu_p not in k (p unramified in k). All available.",
        "cross_statement": "(4.5) equality (C87) false; C88 survives with the J(gamma)gamma presentation."},
    alternate_readings=[
        "k_inf <-> <gamma x^{a-c}, xy^-1 z, xy>: J does not preserve the subgroup; claim fails",
        "k_inf <-> <J(gamma)gamma, xy^-1 z, xy>: claim holds"],
    prover_hint="unclear",
    prover_note="True with k_inf <-> <J(gamma)gamma, xy^-1 z, xy>; lattice part = J-stability and w-2h1-c*h2 in (a+b)Z_p^3; arithmetic part not formalizable in Mathlib.")

rev(claim_id="C89", confidence=0.65,
    evidence=(
        "Walked the whole Section 4.4 chain; lattice facts verified symbolically (checks/C91_C93_lattice.py, checks/C94_C95_rank.py). Two gaps, no counterexample.\n"
        "1. Proof of Prop 4.4.1 (l. 1452): 'p_3 must be inert in P_inf/k, and therefore p_3 cannot be totally inert in P_inf Q_inf/P_inf'. "
        "Write the image of $I_3$ in $\\mathrm{Gal}(P_\\infty Q_\\infty/k)=\\langle x,y\\rangle$ as $x^\\alpha y^\\beta$. The fact used, $(a^2+bc)+(c^2+ab)\\equiv0$, only gives $\\mathrm{ord}_p\\beta\\ge1$. "
        "If $\\alpha$ were a unit, $D/I=\\mathbb Z_p^2/\\langle(\\alpha,\\beta)\\rangle\\cong\\mathbb Z_p$ is procyclic, and 'inert in $P_\\infty$ with residue degree $p^{\\mathrm{ord}\\beta}$ + totally inert in $P_\\infty Q_\\infty/P_\\infty$' is consistent "
        "($0\\to\\mathbb Z_p\\to\\mathbb Z_p\\to\\mathbb Z/p^r\\to0$). The step is rescued by the symmetric congruence $(b^2-ac)+(c^2+ab)\\equiv0$ (true here), which gives $\\mathrm{ord}_p\\alpha\\ge1$, "
        "so $D/I$ has torsion $\\mathbb Z/p^{\\min}$ and is not procyclic: contradiction. Fillable GAP.\n"
        "2. l. 1444 announces 'we show that p is unramified in k_inf/k' but proves and needs 'ramified' (C96, wording).\n"
        "Typo-level false displays in Lemma 4.4.3(i) (l. 1233/1235, see C91) and in the 3x3 display of Lemma 4.4.4 (see C94); none is load-bearing. "
        "Cor 2.3.3 hypotheses verified: non-split (Lemma 4.4.4(iii)), ramified, J-stable <Z, xy^{e}>."),
    checks=["checks/C90_bruteforce.py", "checks/C91_C93_lattice.py", "checks/C94_C95_rank.py"],
    passes={
        "restate": "k CM sextic with (I)(II)(III), dim A(k)/p = 2 => X(k~) != 0.",
        "attack": "Solutions mod p: (c,-c,c) always (a+b=0 case) and c(l^2,l,1) with l^2-l+1=0 when p=1 mod 3; lattice claims checked on all solutions for p<40.",
        "proof_steps": "4.4.2 OK; 4.4.3(i) OK (typos in decompositions); 4.4.3(ii) OK; <Z,x>=<D1,D1b>, <Z,y>=<D2,D2b> OK; 4.4.4(i) OK (imprecise 'k_inf contained in fixed field of <Z,I3>', rank argument still works); (iii) non-split OK; ramified OK; p1,p2 split completely in PQ/k_inf OK; p3 splits in PQ/k_inf GAP (needs both congruences); final contradiction OK.",
        "hypothesis_ledger": "dim=2 used via Cor 4.1.6(iii); Lemma 4.1.7 (non-vanishing in Z_p) for finite index; [7, Lemma 3] external for ramification of p2,p3 in P_inf.",
        "cross_statement": "Uses Lemma 4.4.3(ii) consistently; C96 wording 'unramified' vs 'ramified'."},
    prover_hint="unclear",
    prover_note="Not formalizable (Iwasawa theory); informal proof sound modulo the p3-splitting gap, closed by also using (b^2-ac)+(c^2+ab)=0 mod p.")

rev(claim_id="C90", confidence=0.95,
    evidence=(
        "(ii) first case: $(a^2+3ab+b^2)+(a^2-ab-b^2)=2a(a+b)$ (sympy `sum = 2*a*(a + b)`); second case difference $2ab$. "
        "Exhaustive search over all primes 3..59 and all nonzero $(a,b,c)\\in\\mathbb F_p^3$ with the three congruences: `violations []` for every p "
        "(e.g. `7 #sols 18`, `13 #sols 36`). Solution set $=\\{c(\\lambda^2,\\lambda,1):\\lambda^3=-1\\}$; for p=3 only $\\lambda=-1$."),
    checks=["checks/C90_bruteforce.py"],
    passes={
        "restate": "p odd, (a,b,c) in F_p^3 nonzero, a^2+bc=b^2-ac=c^2+ab=0 => abc!=0, a+b+c!=0, a+b-c!=0.",
        "attack": "brute force p<60 including p=3: none.",
        "proof_steps": "(i) OK; (ii) case 1 OK (p odd cancels 2); case 2 OK.",
        "hypothesis_ledger": "p odd used to cancel 2; nonzero triple used.",
        "cross_statement": "Consistent with Cor 4.1.6(iii)."},
    prover_hint="prove",
    prover_note="ZMod p, p odd prime: case split + linear_combination; (i) from a=0 => b^2=0, c^2=0.")

rev(claim_id="C91", outcome="PROOF_DEFECT", error_detected=True, confidence=0.72, severity="minor",
    category="Algebraic manipulation",
    defect_location="proof of Lemma 4.4.3(i), membership displays (l. 1233 and l. 1235)",
    exact_quote=r"= \gamma^{a+b+c} \cdot x^{a(a+b+c)} \cdot (y^{a+b-c}z^{a+b-c})^c \in \langle D_1, D_1 \rangle",
    evidence=(
        "The lemma itself is TRUE; the two displayed factorisations proving $Z'\\subset\\langle D_1,\\overline{D_1}\\rangle$ are false identities. "
        "checks/C91_C93_lattice.py: `l.1233 printed RHS - g1: [0, 0, 0, -2*c**2]`: $(y^{a+b-c}z^{a+b-c})^c$ gives $z^{c(a+b-c)}$, not $z^{c(a+b+c)}$; correct factor $(y^{a+b-c}z^{a+b+c})^c$. "
        "Second display `= x^{(a+b+c)^2} (y^{a+b-c}z^{a+b+c})^{-(a+b+c)}`: `l.1235 printed RHS - g2: [0, 0, -2*a*c - 2*b*c + 2*c**2, -2*a*c - 2*b*c - 2*c**2]`; correct exponent is $-(a+b-c)$ (sympy `g2 in L1: l2 = -a - b + c`). "
        "With these corrections both memberships hold (the two memberships in $\\langle D_2,\\overline{D_2}\\rangle$ hold as printed); $Z'$ is saturated (minor $(\\gamma,x)=(a+b+c)^3$, unit) of rank 2, $Z$ saturated of rank 2, so $Z=Z'$. Minor: conclusion unaffected."),
    checks=["checks/C91_C93_lattice.py"],
    passes={
        "restate": "Z := <D1,D1b> cap <D2,D2b> in Z_p^4 equals Z' = <g1,g2>, g1=(s,as,ct,cs), g2=(0,s^2,-t^2,-ts), s=a+b+c, t=a+b-c units.",
        "attack": "Symbolic: g1,g2 lie in both rank-3 saturated lattices; rank/saturation argument valid.",
        "proof_steps": "(4.7) OK (written <gamma,x,y,z^c>, whole since c unit); (4.8) OK; l.1233 WRONG exponent; l.1235 WRONG exponent; D2 memberships OK; saturation of Z' OK; Z=Z' OK.",
        "hypothesis_ledger": "s,t units (4.4.2(ii)), c unit (4.4.2(i)); Gal(k~/k) free on gamma,x,y,z (Lemma 4.1.4).",
        "cross_statement": "(4.6) matches Lemma 4.1.4 (sigma^k(gamma) recomputed)."},
    prover_hint="prove",
    prover_note="True: g1 = s*gamma + a*s*x + c*(y^t z^s), g2 = s^2*x - t*(y^t z^s); saturation via unit minors.")

rev(claim_id="C92", confidence=0.93,
    evidence=(
        "checks/C91_C93_lattice.py: `sigma^3=J(gamma) [1, a - b - c, a + b - c, a + b + c]` (matches Lemma 4.1.4), `J(gamma)+gamma == w: [0, 0, 0, 0]`, `s*w-(2g1-g2) = [0, 0, 0, 0]`. "
        "Since $s=a+b+c$ is a unit, $w\\in Z$, so $J(\\gamma)\\equiv\\gamma^{-1}$ mod $Z$; $J$ inverts $x,y,z$; $J$ swaps $D_i\\leftrightarrow\\overline{D_i}$ so $J(Z)=Z$. The printed row reduction is correct."),
    checks=["checks/C91_C93_lattice.py"],
    passes={
        "restate": "(a+b+c)w = 2g1 - g2 with w = J(gamma)gamma; hence J=-1 on Z_p^4/Z.",
        "attack": "symbolic identity exact.",
        "proof_steps": "all OK",
        "hypothesis_ledger": "s unit; J(x)=x^-1 etc. from X(k_cyc)=X^-.",
        "cross_statement": "consistent with 4.4.3(i)."},
    prover_hint="prove",
    prover_note="Ring identity (a+b+c)*w = 2*g1 - g2 componentwise; ring / linear_combination.")

rev(claim_id="C93", confidence=0.9,
    evidence=(
        "$I_3=\\gamma x^{a-c}y^{a+b}z^{b+c}$, $\\overline{I_3}=\\gamma x^{-b}y^{-c}z^{a}$ (recomputed from $\\sigma$). "
        "$\\langle D_1,\\overline{D_1},I_3,\\overline{I_3}\\rangle=\\langle\\gamma,x,y^{-c}z^a,y^{a+b}z^{b+c}\\rangle$ ($y^tz^s$ is the product of the last two). "
        "$\\det\\begin{pmatrix}-c&a\\\\a+b&b+c\\end{pmatrix}=-((a^2+bc)+(c^2+ab))\\neq0$ by Lemma 4.1.7: finite index. "
        "$\\langle Z,x\\rangle$: minor $(\\gamma,x,z)=(a+b-c)(a+b+c)^2$ unit, so saturated rank 3 inside saturated rank 3 $\\langle D_1,\\overline{D_1}\\rangle$: equal. "
        "$\\langle Z,y\\rangle$: minor $(a+b+c)^3$, equal to $\\langle D_2,\\overline{D_2}\\rangle$. Reading note: the printed group must include $\\overline{I_3}$ (bar lost in extraction)."),
    checks=["checks/C91_C93_lattice.py"],
    passes={
        "restate": "finite index of <D1,D1b,I3,I3b>; <Z,x>=<D1,D1b>; <Z,y>=<D2,D2b>.",
        "attack": "symbolic minors.",
        "proof_steps": "OK; unramified in PQ/P_inf at p3 follows since finite index means I3's image meets <x> trivially.",
        "hypothesis_ledger": "Lemma 4.1.7 non-vanishing in Z_p; 4.4.2(ii) units.",
        "cross_statement": "OK"},
    prover_hint="prove",
    prover_note="Determinant identity + unit minors over Z_p; pure ring computations.")

rev(claim_id="C94", outcome="PROOF_DEFECT", error_detected=True, confidence=0.7, severity="minor",
    category="Algebraic manipulation",
    defect_location="Lemma 4.4.4, 3x3 matrix display tied to the choice of sign/d (around l. 1312-1325)",
    exact_quote=r"0 & (a+b+c)^2 & -(a+b-c)(a+b+c) \\",
    evidence=(
        "Substantive content is TRUE: $\\langle Z,xy^{e}\\rangle$ ($e=\\pm1+pd$) is saturated for every $e$ (minor $(\\gamma,x,z)=(a+b-c)(a+b+c)^2$, unit), so $k_\\infty/k$ and $P_\\infty Q_\\infty/k_\\infty$ are $\\mathbb Z_p$-extensions; "
        "the rank-4 argument for $\\mathfrak p_3$ works since the determinant is a nonzero multiple of $\\beta-e\\alpha$ and the choice of $d$ gives $\\beta\\neq e\\alpha$; $\\langle Z,I_3\\rangle=\\langle Z,\\overline{I_3}\\rangle$ by $J=-1$; $\\alpha,\\beta\\neq0$ by the finite-index statements (C93). "
        "But the displayed similarity is false as printed: rows $(s,as,ct),(0,s^2,-ts),(0,1,e)$ have determinant `(a + b + c)**2*(a*e + a + b*e + b + c*e - c)` $=s^2(se+t)$; in the case $a+b\\equiv0$, $e\\equiv1$: $s+t=2(a+b)\\equiv0$, so the matrix is singular mod p and is not $\\sim$ the unimodular $\\begin{pmatrix}1&0&*\\\\0&0&1\\\\0&1&*\\end{pmatrix}$. "
        "checks/C94_C95_rank.py: `printed3x3 singular` equals the number of $a+b\\equiv0$ solutions for every p<40 (e.g. `13 sols 36 printed3x3 singular 12`), whereas with the entry corrected to $-(a+b-c)^2$ (columns $\\gamma,x,y$, matching $g_2$): `corrected singular 0`. "
        "Also (i) says 'k_inf is contained in the fixed field by <Z,I_3>'; ramification only gives $\\langle Z,I_3\\rangle\\cap\\langle Z,xy^e\\rangle\\supsetneq Z$, which still yields rank 3, so the contradiction stands. The statement text of Lemma 4.4.4 is garbled in the manuscript."),
    checks=["checks/C94_C95_rank.py"],
    passes={
        "restate": "With <Z,I3>=<Z,x^alpha y^beta>, k_inf <-> <Z, x y^e>, e=+1+pd (a+b=0) or -1+pd (a+b!=0): (i) k_inf/k, PQ/k_inf Z_p-extensions, p3,p3b unramified in PQ/k_inf; (ii) J=-1 on Gal(k_inf/k); (iii) primes above p non-split and ramified in k_inf/k.",
        "attack": "All rank claims checked on all solutions mod p for p<40; only the printed 3x3 display fails.",
        "proof_steps": "(i) OK (display typo; 'contained in fixed field' imprecise); (ii) OK; (iii) OK (see C95); ramified OK (l.1444 says 'unramified', concludes 'ramified': C96).",
        "hypothesis_ledger": "d used for beta != e*alpha; e unit used for p1 non-split.",
        "cross_statement": "Row 2 of the 3x3 display inconsistent with g2 = (0,s^2,-t^2,-ts) used everywhere else."},
    prover_hint="prove",
    prover_note="Lattice parts provable: saturation via the (gamma,x,z) minor; the display should read -(a+b-c)^2.")

rev(claim_id="C95", confidence=0.93,
    evidence=(
        "Case $a+b\\equiv0$: with $b=-a$, $g_1\\equiv(c,ac,-c^2,c^2)$, $g_2\\equiv(0,c^2,-c^2,c^2)$ as printed; subsequent row operations correct; rank 4 since $(0,1,-1),(0,1,1)$ are independent (p odd). "
        "Case $a+b\\not\\equiv0$: `r1 - s r4 = [0, c*(a + b + c), -a**2 - 2*a*b - b**2 - c**2, c*(a + b + c)]`, `r2 - s^2 r3 = [0, 0, 4*c*(a + b), -(a + b - c)*(a + b + c)]`, exactly as printed; rank 4 as $4(a+b)c$ is a unit. "
        "Exhaustive over all solutions mod p, p<40: `C95 p3 rank<4 0`, `p1 rank<4 0`. For $\\overline{D_1},D_2,\\overline{D_2}$: each contains x or y and $\\langle Z,x,y\\rangle$ is everything (det $-(a+b-c)(a+b+c)^2$)."),
    checks=["checks/C94_C95_rank.py", "checks/C91_C93_lattice.py"],
    passes={
        "restate": "<Z,xy^e,D_i> = Z_p^4 for all six primes, so all are non-split in k_inf/k.",
        "attack": "all instances p<40.",
        "proof_steps": "all row operations OK",
        "hypothesis_ledger": "c unit, a+b unit in case 2, p odd.",
        "cross_statement": "p3b via J (4.4.3(ii)) OK."},
    prover_hint="prove",
    prover_note="Rank over ZMod p: exhibit a 4x4 minor that is a unit multiple of c^k or 4(a+b)c.")

here = os.path.dirname(os.path.abspath(__file__))
audit = os.path.join(os.path.dirname(here), "audit")
paper = os.path.join(os.path.dirname(os.path.dirname(here)), "paper.md")
t = open(paper, encoding="utf8").read()
for r in R:
    if r["exact_quote"]:
        assert r["exact_quote"] in t, r["claim_id"]
out = os.path.join(audit, "adversary_B12.json")
json.dump({"reviews": R}, open(out, "w", encoding="utf8"), ensure_ascii=False, indent=1)
print("ok", len(R), out)
