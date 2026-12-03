import json, os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
t = open(os.path.join(os.path.dirname(D), 'paper.md'), encoding='utf-8').read()
q26 = 'The optimal rate is (log₂ ξ(G^{(m)}))/m, where we recall that Ḡ^{(m)} denotes the complement'
q27 = "Let (x, x') ∈ E(Ḡ^{(m)}). The protocol Π is zero-error, so"
q28 = r'R_\text{quantum} = \inf_m \frac{\log_2 \xi(G^{(m)})}{m}'
for q in [q26, q27, q28]:
    assert q in t, q
out26 = """A: X={0,1,2}, Y={0}, f(x,y)=x
A m=1: |V|=3 complete=True; xi_paper(G^(m))=1 -> Lemma 4 rate 0; 1-dim protocol zero-error? False; needed d = 3 (pairwise orthogonal), true rate = 1.5850
A m=2: |V|=9 complete=True; xi_paper(G^(m))=1 -> Lemma 4 rate 0; 1-dim protocol zero-error? False; needed d = 9 (pairwise orthogonal), true rate = 1.5850
B m=1: edges of G = set(); (0,1) in E(Gbar)
B: d=1 protocol with rho_0 = rho_1 zero-error? True; <psi(0),psi(1)> = 1.0 (not orthogonal although (0,1) in E(Gbar))
B: xi_paper(G) for edgeless G on 2 vertices = 2 -> Lemma 4 rate log2 2 = 1, true optimal rate 0"""
theta_out = """C5: theta=2.23625 theta^2=5.00079 theta(strong^2)=5.00073 theta(OR^2)=5.00035
P3: theta=2.00000 theta^2=4.00000 theta(strong^2)=4.00000 theta(OR^2)=4.00000
star3+iso: theta=4.00000 theta^2=16.00000 theta(strong^2)=16.00000 theta(OR^2)=16.00000
paw: theta=2.00018 theta^2=4.00073 theta(strong^2)=4.00053 theta(OR^2)=4.00037"""


def rev(**k):
    base = dict(severity=None, category=None, defect_location=None, exact_quote=None,
                missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[],
                alternate_readings=[], new_claim_suggested=None)
    base.update(k)
    return base


R = []
R.append(rev(
    claim_id="C24", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.85,
    evidence=("Chain: Lemma 1 gives $\\alpha(G^{\\boxtimes m})\\le\\vartheta(G^{\\boxtimes m})$; Lemma 2 (iterated) gives "
              "$\\vartheta(G^{\\boxtimes m})=\\vartheta(G^{\\vee m})=\\vartheta(G)^m$; Prop. 5 ($G^{\\boxtimes m}\\subseteq G^{(m)}\\subseteq G^{\\vee m}$, "
              "needs Assumption 1, standing) plus Prop. 9 (antitone) sandwiches $\\vartheta(G^{(m)})$ between two equal numbers; Lemma 3 gives the last "
              "inequality. Conventions consistent (Lovasz: non-adjacent orthogonal, $\\vartheta\\ge\\alpha$). Numerical check of multiplicativity under "
              "both products (min $\\lambda_{max}$ formulation, scipy):\n```\n" + theta_out + "\n```\n"
              "Side note (not this claim): Prop. 8 as printed, $\\xi(G)\\le\\chi(G)$, is false in the paper's convention (edgeless $G$ on $n$ vertices: "
              "$\\xi=n$, $\\chi=1$); the correct form $\\xi(\\bar G)\\le\\chi(G)$ is how l. 326 uses it. Theorem 3 does not use Prop. 8."),
    stated_elsewhere="Assumption 1 (l. 104), needed by Prop. 5",
    checks=["checks/C24_theta_products.py"],
    passes=dict(
        restate="Finite f-confusion graph G under Assumption 1: alpha(G^{⊠m}) <= theta(G^{⊠m}) = theta(G)^m = theta(G^{(m)}) = theta(G^{∨m}) <= xi(G^{∨m}).",
        attack="C5, P3, star+isolated, paw: theta multiplicative under strong and OR squares numerically; K_n / edgeless boundary trivially fine.",
        proof_steps="Appendix E not in readable text; chain Lemma1 / Lemma2 / Prop5 / Prop9 / Lemma3 reconstructed: all OK.",
        hypothesis_ledger="Assumption 1 used via Prop. 5; finiteness for theta.",
        cross_statement="Lemma 3 (theta <= xi, same convention) consistent; Prop. 8 misprint noted, unused."),
    prover_hint="prove",
    prover_note="sandwich Prop5 + antitonicity Prop9 + Lemma 2 at both ends; theta not in Mathlib, informal only."))
R.append(rev(
    claim_id="C25", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.85,
    evidence=("Necessity: if $(x,x')\\in E(G^{(m)})$ there is $y$ with $p(x,y)p(x',y)>0$ and $z=f^{(m)}(x,y)\\ne z'=f^{(m)}(x',y)$; zero error forces "
              "$\\mathrm{Tr}(\\Lambda^z_y\\rho_x)=1=\\mathrm{Tr}(\\Lambda^{z'}_y\\rho_{x'})$, and $\\Lambda^{z}\\le I-\\Lambda^{z'}$ puts $\\mathrm{supp}\\,\\rho_x$ in "
              "$\\ker\\Lambda^{z'}$ and $\\mathrm{supp}\\,\\rho_{x'}$ in the 1-eigenspace of $\\Lambda^{z'}$, so $\\rho_x\\perp\\rho_{x'}$. Sufficiency: for fixed $y$, "
              "inputs with $p(x,y)>0$ and different outputs are adjacent in $G^{(m)}$, so the spans of supports of distinct output classes are mutually "
              "orthogonal; their projectors plus the remainder form a zero-error POVM. Mixed states handled through supports."),
    passes=dict(
        restate="Protocol zero-error iff rho_x ⟂ rho_x' for every edge (x,x') of G^{(m)}.",
        attack="edgeless and complete G, mixed states: no failure.",
        proof_steps="pointer to Section V; argument reconstructed, OK.",
        hypothesis_ledger="none beyond the definitions.",
        cross_statement="This correct edge set E(G^{(m)}) conflicts with E(Ḡ^{(m)}) used in the converse of Lemma 4 (C27)."),
    alternate_readings=["'(x, x') ∈ G^{(m)}' read as an edge of G^{(m)} (only sensible reading)"],
    prover_hint="prove",
    prover_note="Tr(Λρ)=1 forces support into the 1-eigenspace; partition by z for sufficiency."))
R.append(rev(
    claim_id="C26", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.8, severity="critical",
    category="Cross-statement inconsistency",
    defect_location="Lemma 4 statement (l. 184) and first sentence of its proof (l. 186)",
    exact_quote=q26,
    evidence=("With Definition 4 (non-adjacent vertices orthogonal), zero error (C25) requires orthogonality on the EDGES of $G^{(m)}$, i.e. an orthogonal "
              "representation of $\\bar G^{(m)}$; the optimal dimension is $\\xi(\\bar G^{(m)})$, not $\\xi(G^{(m)})$. The proof builds $\\varphi$ on $\\bar G^{(m)}$ but "
              "gives it codomain $\\mathbb{C}^{\\xi(G^{(m)})}$, which need not exist. Script output:\n```\n" + out26 + "\n```\n"
              "A: $G^{(m)}=K_{3^m}$, $\\xi(G^{(m)})=1$, Lemma 4 gives rate 0, true rate $\\log_2 3$. B: $G$ edgeless, $\\xi(G)=2$, Lemma 4 gives rate 1, true rate 0. "
              "The clause 'where we recall that Ḡ^{(m)} denotes the complement' shows the intended statement is $\\log_2\\xi(\\bar G^{(m)})/m$; the overline may "
              "have been lost in transcription (overlines survive at l. 302, 326). Footnote 3's alternative convention would make $\\xi(G^{(m)})$ right, but the "
              "paper fixes Definition 4 and uses it in Props 6-7 and Lemma 3. Section VI survives because powers of C5 are self-complementary up to the "
              "strong/OR swap."),
    counterexample="X={0,1,2}, Y={0}, p uniform, f(x,y)=x: G^{(1)}=K_3, xi(K_3)=1 (Def. 4), but 3 pairwise orthogonal states are needed (rate log2 3).",
    checks=["checks/C26_lemma4_convention.py"],
    passes=dict(
        restate="For fixed m, f, p: min over zero-error protocols of (1/m) log2 d equals (1/m) log2 xi(G^{(m)}), xi in Def. 4 convention.",
        attack="K_n (|Y|=1, f=x) and edgeless G (diagonal p, f=x) break it in opposite directions.",
        proof_steps="Achievability with phi an orth. rep. of Ḡ: OK (different-z inputs sharing y are G-adjacent, so Π_z mutually orthogonal). Codomain C^{xi(G^{(m)})}: WRONG (should be xi(Ḡ^{(m)})). Converse: WRONG edge set (C27).",
        hypothesis_ledger="Assumption 1 not involved; both counterexamples satisfy it.",
        cross_statement="Conflicts with Definition 4 + C25; Theorem 4 (C28) inherits the error."),
    alternate_readings=["Def. 4 convention (paper's own): false as stated",
                        "Footnote-3 'adjacent orthogonal' convention: true, but inconsistent with Def. 4, Props 6-7, Lemma 3 and the proof's use of Ḡ",
                        "Intended xi(Ḡ^{(m)}) with Def. 4: true"],
    prover_hint="refute",
    prover_note="witness G^{(1)}=K_3 from f(x,y)=x with |Y|=1: xi=1 but any zero-error protocol needs d>=3; corrected xi(Ḡ^{(m)}) version is provable."))
R.append(rev(
    claim_id="C27", outcome="PROOF_DEFECT", error_detected=True, confidence=0.8, severity="minor",
    category="Invalid inference",
    defect_location="proof of Lemma 4, converse direction (l. 192)",
    exact_quote=q27,
    evidence=("Zero error forces $\\rho_x\\perp\\rho_{x'}$ only for confusable pairs, $(x,x')\\in E(G^{(m)})$ (C25). For $(x,x')\\in E(\\bar G^{(m)})$ nothing is forced. "
              "Script example B: $X=Y=\\{0,1\\}$, $p(0,0)=p(1,1)=1/2$, $f=x$: $G$ edgeless, $(0,1)\\in E(\\bar G)$, the $d=1$ protocol $\\rho_0=\\rho_1$ is zero-error "
              "(Bob outputs $y$), yet $\\rho_0\\not\\perp\\rho_1$. Also, under Definition 4 an orthogonal representation of $\\bar G^{(m)}$ needs orthogonality on the "
              "NON-edges of $\\bar G^{(m)}$ (= edges of $G^{(m)}$), so the step checks the wrong set in either convention. The spectral implication "
              "(orthogonal mixtures with positive weights have pairwise orthogonal eigenvectors) is correct. Repair: take $(x,x')\\in E(G^{(m)})$; then $\\psi$ is "
              "an orthogonal representation of $\\bar G^{(m)}$ in Def. 4's sense and $d\\ge\\xi(\\bar G^{(m)})$."),
    counterexample="X=Y={0,1}, p(0,0)=p(1,1)=1/2, f(x,y)=x: (0,1) in E(Ḡ), zero-error d=1 protocol with rho_0=rho_1.",
    checks=["checks/C26_lemma4_convention.py"],
    passes=dict(
        restate="For (x,x') in E(Ḡ^{(m)}), a zero-error protocol has rho_x ⟂ rho_x', so the chosen eigenvectors form an orthogonal representation of Ḡ^{(m)}.",
        attack="diagonal-support source with f=x refutes the first implication.",
        proof_steps="eigenvector choice: OK; 'zero-error => rho_x ⟂ rho_x' on E(Ḡ)': WRONG; mixed orthogonality => eigenvector orthogonality: OK; 'orthogonal representation' conclusion: checked on wrong edge set.",
        hypothesis_ledger="zero-error is used, but for the wrong pairs.",
        cross_statement="Inconsistent with C25 (l. 55), which correctly uses edges of G^{(m)}."),
    alternate_readings=["Under footnote-3 convention the conclusion matches the checked set, but the premise (zero error forces orthogonality on E(Ḡ)) is false regardless"],
    prover_hint="refute",
    prover_note="witness: diagonal p on {0,1}^2, f=x, constant 1-dim state; the corrected step over E(G^{(m)}) is provable."))
R.append(rev(
    claim_id="C28", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.75, severity="critical",
    category="Cross-statement inconsistency",
    defect_location="Theorem 4 statement (l. 202)",
    exact_quote=q28,
    evidence=("Inherits C26. Example A for every m: $G^{(m)}=K_{3^m}$, $\\xi(G^{(m)})=1$ (Def. 4), formula gives $R_{quantum}=0$, but every zero-error protocol needs "
              "$3^m$ pairwise orthogonal states, so $R_{quantum}=\\log_2 3$. Correct form: $\\inf_m\\log_2\\xi(\\bar G^{(m)})/m$. The proof mechanics are fine: "
              "$G^{(m)}\\boxtimes G^{(n)}\\subseteq G^{(m+n)}$ (Assumption 1 for equal coordinates) gives, with Props 6-7, "
              "$\\xi(\\bar G^{(m+n)})\\le\\xi(\\bar G^{(m)}\\vee\\bar G^{(n)})\\le\\xi(\\bar G^{(m)})\\xi(\\bar G^{(n)})$, so $\\log\\xi$ is subadditive and Fekete gives lim = inf. "
              "Possibly an overline lost in transcription (see C26)."),
    counterexample="f(x,y)=x, |Y|=1, |X|=3: formula gives 0, true rate log2 3.",
    checks=["checks/C26_lemma4_convention.py"],
    passes=dict(
        restate="R_quantum := lim_m (1/m) log2(min d of an m-block zero-error protocol) = inf_m (1/m) log2 xi(G^{(m)}).",
        attack="complete confusion graph refutes the literal formula for all m.",
        proof_steps="submultiplicativity: OK (strong-product embedding); Fekete: OK; identification of block optimum with xi(G^{(m)}): WRONG (C26).",
        hypothesis_ledger="Assumption 1 used in block concatenation.",
        cross_statement="Depends on C26; Section VI uses it only for self-complementary C5 powers, so Prop. 10/11 values survive."),
    alternate_readings=["with xi(Ḡ^{(m)}): true"],
    prover_hint="refute",
    prover_note="same K_3 witness as C26; corrected version via Fekete on log xi(Ḡ^{(m)})."))
R.append(rev(
    claim_id="C29", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.85,
    evidence=("If $(\\mathbf x,\\mathbf x')\\in E(G^{(m+n)})$, the witnessing $y$ restricted to a block where $f$ differs witnesses adjacency in $G^{(m)}$ or $G^{(n)}$, "
              "so $G^{(m+n)}\\subseteq G^{(m)}\\vee G^{(n)}$ and $\\chi(G^{(m+n)})\\le\\chi(G^{(m)}\\vee G^{(n)})\\le\\chi(G^{(m)})\\chi(G^{(n)})$ (Prop. 4). "
              "$a_m=\\log\\chi(G^{(m)})\\ge0$ is subadditive and finite (finite alphabets, nonempty X), so Fekete gives lim = inf."),
    stated_elsewhere="finite alphabets (A1/A3); with infinite X, chi may be infinite",
    passes=dict(
        restate="lim_m (1/m) log chi(G^{(m)}) exists and equals inf_m.",
        attack="edgeless / complete G: constant sequences, fine.",
        proof_steps="no proof given; subadditivity + Fekete reconstructed: OK.",
        hypothesis_ledger="finiteness of chi needed, implicit.",
        cross_statement="consistent with Prop. 4 and Prop. 5."),
    prover_hint="prove",
    prover_note="G^{(m+n)} <= G^{(m)} ∨ G^{(n)}, chi submultiplicative, Fekete (Mathlib Subadditive.tendsto_lim)."))
R.append(rev(
    claim_id="C51", outcome="CANNOT_REVIEW", error_detected=False, confidence=0.5,
    evidence=("Tables I-III are embedded images (l. 213/217/221), skipped per instructions. Internal consistency only: the claim matches Theorem 1 (a)/(b) and "
              "the stated m-instance graphs (l. 100). Example (1) (l. 34-38, f = [X=Y]) is all-C1 (0 supports y in {0,1}, 2 supports {2,3}). "
              "Minor slip: l. 226 says 'From Table I' for g, which is Table II."),
    passes=dict(
        restate="All non-edges of G_f are C1, of G_g are C2; G_h has both.",
        attack="tables not inspectable.",
        proof_steps="manual check, not reproducible here.",
        hypothesis_ledger="n/a",
        cross_statement="consistent with Theorem 1 and l. 100; table-label slip at l. 226."),
    prover_hint="unclear",
    prover_note="needs the table entries; then a finite decide check."))
R.append(rev(
    claim_id="C52", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.65,
    evidence=("For f(X,Y)=X all non-edges are C1, so $G^{(m)}=G^{\\boxtimes m}\\subseteq G^{\\vee m}$ and the asymptotic rate is at most "
              "$\\lim\\frac1m\\log\\chi(G^{\\vee m})=\\log\\chi_f(G)$ (McEliece-Posner [10], Berge-Simonovits [11]). Kneser graphs $K(n,k)$ have $\\chi=n-2k+2$ "
              "arbitrarily large and $\\chi_f=n/k\\le2+\\varepsilon$; any graph is a confusion graph (Theorem 2(a) construction). Hence one-shot rate "
              "$\\ge\\log_2\\chi$ and asymptotic rate $\\le\\log_2(2+\\varepsilon)\\le2+\\varepsilon$. The paper's '≤ 2+ε' is weaker than the natural $\\log_2(2+\\varepsilon)$ "
              "(probably a dropped 'log'), but true as stated."),
    passes=dict(
        restate="for all chi, eps > 0 there is an instance with one-shot rate >= log2 chi and asymptotic rate <= 2+eps.",
        attack="looked for an over-claim; bound is loose but valid.",
        proof_steps="cited; Kneser + fractional chromatic route OK.",
        hypothesis_ledger="n/a",
        cross_statement="consistent with Prop. 5 and Def. 2."),
    alternate_readings=["'2+ε' as a number of colours (chi_f <= 2+eps): also true"],
    prover_hint="unclear",
    prover_note="literature claim; route via Kneser graphs and lim chi(G^{∨m})^{1/m} = chi_f."))
json.dump({"reviews": R}, open(os.path.join(D, 'audit', 'adversary_A4.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print("ok", len(R))
