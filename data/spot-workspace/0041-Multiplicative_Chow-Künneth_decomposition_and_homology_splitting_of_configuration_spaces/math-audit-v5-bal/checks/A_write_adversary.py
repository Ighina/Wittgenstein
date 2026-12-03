import json, os
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
paper = open(os.path.join(A, '..', 'paper.md'), encoding='utf-8').read()
q01 = r"[\Delta_{(3)}] = \sum_{i + j + k = 2d} (\pi_i \times \pi_j \times \pi_k)_*[\Delta_{(3)}] \in CH_d(X^3)."
assert q01 in paper


def nd(cid, conf, ev, passes, hint, note, checks=None, alt=None):
    return {"claim_id": cid, "outcome": "NO_DEFECT_FOUND", "error_detected": False, "confidence": conf,
            "severity": None, "category": None, "defect_location": None, "exact_quote": None,
            "evidence": ev, "missing_hypothesis": None, "stated_elsewhere": None, "counterexample": None,
            "checks": checks or [], "passes": passes, "alternate_readings": alt or [],
            "prover_hint": hint, "prover_note": note, "new_claim_suggested": None}


R = []
R.append({
    "claim_id": "C01", "outcome": "COUNTEREXAMPLE", "error_detected": True, "confidence": 0.82,
    "severity": "minor", "category": "Cross-statement inconsistency",
    "defect_location": "Intro, display after 'Equivalently, the class of the small diagonal' (l. 11-13): index set of the sum",
    "exact_quote": q01,
    "evidence": (
        "The index constraint $i+j+k=2d$ contradicts the paper's own curve computation (l. 17-31). "
        "For $d=1$, (1) together with the l. 31 identities "
        "$\\Delta_{(2)}\\times o_X=\\sum_{i+j=2}(\\pi_i\\times\\pi_j\\times\\pi_2)_*[\\Delta_{(3)}]$ and "
        "$[X]\\times o_X\\times o_X=(\\pi_0\\times\\pi_2\\times\\pi_2)_*[\\Delta_{(3)}]$ expands "
        "(inclusion-exclusion over the three placements) to "
        "$[\\Delta_{(3)}]=\\sum_{i+j+k=4}(\\pi_i\\times\\pi_j\\times\\pi_k)_*[\\Delta_{(3)}]$, i.e. the constraint $i+j+k=4d$. "
        "The operators $\\Pi_{ijk}=\\pi_i\\times\\pi_j\\times\\pi_k$ are orthogonal idempotents and "
        "$\\{i+j+k=2\\}\\cap\\{i+j+k=4\\}=\\emptyset$, so both decompositions can hold only if $[\\Delta_{(3)}]=0$, which is false. "
        "This does not depend on the action convention for correspondences. "
        "Exact check on $X=\\mathbb P^1$ (multiplicative, $\\pi_1=0$, projectors of l. 28), `checks/C01_index_sum_P1.py`:\n"
        "```\nconvention std: sum_(i+j+k=2) = [D3]? True ; sum_(i+j+k=4) = [D3]? False ; (pi0 x pi2 x pi2)_*[D3] = 0 ; equals [X]x o x o? False\n"
        "convention tr : sum_(i+j+k=2) = [D3]? False; sum_(i+j+k=4) = [D3]? True ; (pi0 x pi2 x pi2)_*[D3] = 1*Xxoxo ; equals [X]x o x o? True\n```\n"
        "Take the convention in which the paper's l. 31 identity holds, so that $\\pi_0=[X]\\times o_X$ projects onto $h^0$. "
        "Then $(\\pi_i\\times\\pi_j\\times\\pi_k)_*[\\Delta_{(3)}]$ is the $H^i\\otimes H^j\\otimes H^k$ component, and "
        "$[\\Delta_{(3)}]$ has cohomological degree $4d$. The displayed sum over $i+j+k=2d$ is therefore a sum of homologically "
        "trivial cycles and cannot equal $[\\Delta_{(3)}]$, whose class is nonzero. The correct condition is $i+j+k=4d$, "
        "equivalently $\\sum_{i+j=k}(\\pi_i\\times\\pi_j\\times{}^t\\pi_k)_*$. Severity is minor: the definition is repairable "
        "and nothing later uses the index set."),
    "missing_hypothesis": None, "stated_elsewhere": None,
    "counterexample": ("X = P^1, o_X = a point, projectors of l. 28 (pi_1 = 0). In the convention where l. 31 holds, "
                       "the sum over i+j+k=2 of (pi_i x pi_j x pi_k)_*[D3] is 0, but [D3] = Xxoxo + oxXxo + oxoxX. "
                       "In the other convention, l. 31 fails instead."),
    "checks": ["checks/C01_index_sum_P1.py"],
    "passes": {
        "restate": ("X smooth proper of dim d with CK projectors pi_i. Claim: the product h^i(x)h^j -> h^k vanishes unless "
                    "i+j=k iff [D3] = sum over i+j+k=2d of (pi_i x pi_j x pi_k)_*[D3] in CH_d(X^3)."),
        "attack": ("Degree count: [D3] has codim 2d in X^3, so its Kunneth components satisfy i+j+k=4d (cohomological). "
                   "The P^1 computation confirms the failure under the convention the paper uses at l. 31."),
        "proof_steps": ("No proof (cited to SV16). Unwinding gives pi_k o D3 o (pi_i(x)pi_j) = (tpi_i x tpi_j x pi_k)_*D3 "
                        "= (pi_{2d-i} x pi_{2d-j} x pi_k)_*D3, so i+j=k becomes i'+j'+k=4d. The stated constant 2d: WRONG."),
        "hypothesis_ledger": "Self-duality tpi_i = pi_{2d-i} is implicit. The defect does not depend on it.",
        "cross_statement": "Contradicts C02 and C03 (l. 22, l. 31), which give i+j+k=4 for d=1."},
    "alternate_readings": [
        "Read (pi)_* with the standard p2_*(alpha.p1^*) convention, so that pi_0=[X]x o projects to H^2. Then the 2d formula "
        "holds, but the l. 31 identity [X]x o x o = (pi0 x pi2 x pi2)_*[D3] fails. No single convention makes both lines true."],
    "prover_hint": "refute",
    "prover_note": ("Not in Mathlib. Refute informally via P^1: the i+j+k=2 sum is homologically trivial while [D3] is not. "
                    "The fix is 4d."),
    "new_claim_suggested": None})

R.append(nd(
    "C02", 0.85,
    ("(1) is the Gross–Schoen modified-diagonal relation $\\Delta_{123}=\\sum\\Delta_{ij}-\\sum\\Delta_i$, with "
     "$\\Delta_{12}=\\Delta_{(2)}\\times o_X$ and $\\Delta_1=[X]\\times o_X\\times o_X$. With the l. 28 projectors and l. 31, "
     "its RHS equals $\\sum_{i+j+k=4}\\Pi_{ijk}[\\Delta_{(3)}]$, the multiplicativity condition for d=1. It was checked exactly "
     "on $\\mathbb P^1$ (eq (1) RHS = [D3]: True, `checks/C01_index_sum_P1.py`). The conflict with C01's index constant is "
     "reported on C01."),
    {"restate": "For a curve with deg o_X=1 and pi_0=[X]x o, pi_2=o x [X], pi_1=Delta-pi_0-pi_2: multiplicativity <=> (1).",
     "attack": "The P^1 exact check passes. Signs and the permutation count were verified by inclusion-exclusion.",
     "proof_steps": "Specialisation via l. 31: OK, given the 4d form of C01.",
     "hypothesis_ledger": "deg o_X = 1 is used for the idempotence of pi_0 and pi_2.",
     "cross_statement": "Consistent with C03. Inconsistent with C01 as written (2d vs 4d); the defect is placed on C01."},
    "prove", "Expand (1) with the l. 31 identities into the sum over i+j+k=4.", ["checks/C01_index_sum_P1.py"]))

R.append(nd(
    "C03", 0.85,
    ("$(\\mathrm{id}\\times\\mathrm{id}\\times\\pi_2)_*[\\Delta_{(3)}]=\\Delta_{(2)}\\times o_X$, and "
     "$\\sum_{i+j=2}(\\pi_i\\times\\pi_j)_*\\Delta_{(2)}=\\Delta_{(2)}$ because the other components vanish by orthogonality. "
     "$(\\pi_0\\times\\pi_2\\times\\pi_2)_*[\\Delta_{(3)}]=[X]\\times o\\times o$ holds in the transposed action convention, "
     "the one in which $\\pi_0=[X]\\times o_X$ is the projector onto $h^0$. This was verified exactly on $\\mathbb P^1$ "
     "(`checks/C01_index_sum_P1.py`, True under 'tr'). These identities fix the index sum at $4d$, so they contradict "
     "C01's $2d$; see C01."),
    {"restate": "Delta2 x o = sum over i+j=2 of (pi_i x pi_j x pi_2)_*D3, and X x o x o = (pi0 x pi2 x pi2)_*D3.",
     "attack": "P^1 check: holds in the convention compatible with pi_0=[X]x o projecting onto h^0.",
     "proof_steps": "Direct correspondence computation: OK.",
     "hypothesis_ledger": "Convention of l. 28.",
     "cross_statement": "Implies i+j+k=4d, against C01."},
    "prove", "Compute the push-forwards of the small diagonal factorwise.", ["checks/C01_index_sum_P1.py"],
    ["Under the standard p2_* convention the second identity fails (it gives 0 on P^1). The charitable reading is the transposed convention."]))

R.append(nd(
    "C04", 0.75,
    ("The equivalence of (1) with vanishing of the Gross–Schoen cycle is standard (GS95; Shen–Vial). For $g\\ge 2$, GS vanishing "
     "forces $(2g-2)o_X=K_X$ in $CH_0\\otimes\\mathbb Q$ (FLV21b / S.-W. Zhang). For the canonical $o_X$, GS vanishing is "
     "equivalent to Ceresa vanishing (S.-W. Zhang). Attributing that equivalence to [Cer83] is unusual, but it is a citation "
     "issue, not a mathematical defect. The factor $\\frac1{2g-2}$ needs $g\\ge 2$, which the context implies, so this is "
     "not a finding."),
    {"restate": "GS(o_X)=0 => o_X = K_X/(2g-2); in that case GS=0 <=> Ceresa=0.",
     "attack": "For g=0 or 1 the formula is undefined (the GS cycle vanishes for every base point). Excluded by the implicit g>=2.",
     "proof_steps": "Citation only.",
     "hypothesis_ledger": "Implicit g >= 2 (assumptions.md).",
     "cross_statement": "Uses C02, which is consistent."},
    "unclear", "Citation-level. State g >= 2 explicitly if formalised.", None,
    ["For g = 1 the statement is literally undefined. Under the implicit g >= 2 it is fine."]))

R.append(nd(
    "C05", 0.82,
    ("Recomputed from the Kriz/Totaro model $E=H(\\Sigma^3)[G_{12},G_{13},G_{23}]/\\sim$ with $dG_{ab}=[\\Delta_{ab}]$, "
     "weight by weight in degree 4.\n"
     "- **Weight 6** ($E^{2,2}$, 2-dim $\\otimes pt$): $d$ is injective, so it contributes 0.\n"
     "- **Weight 5**: $E^{3,1}$ has 6 copies of $H$; subtract 3 (rank of $d$ into $E^{5,0}$) and 2 (incoming from $E^{1,2}$). "
     "One copy of $V_1$ remains. By Euler characteristic its $S_3$ character is $2P_3-\\sigma_{21}-P_3=(1,1,1)=\\sigma_3$.\n"
     "- **Weight 4**: the coker of $E^{2,1}\\to E^{4,0}$. On the $\\mathrm{Sym}^2H$ piece the incidence matrix has rank 2, so one "
     "copy of $V_2$ survives and $(12)$ acts on it by $-1$ ($\\sigma_{111}$). On $\\Lambda^2H$ the rank is 3, so $V_{11}$ and "
     "the invariants are killed.\n"
     "Output of `checks/C05_weight4_incidence.py`: `Sym^2 H = V_2 : rank 2 coker dim 1`; `Lambda^2 H : rank 3 coker 0`; "
     "`(12) acts by -1`; `weight-5 S_3 character: [1,1,1]`. So Gr H^4 = V_2 (x) sigma_111 + V_1 (x) sigma_3, as claimed. "
     "The signs were derived by hand; the full model was not computed by machine."),
    {"restate": "Gr^W H^4(F(Sigma_g,3),Q) = V_2 (x) sigma_111 + V_1 (x) sigma_3 as Sp_2g x S_3 reps, for g large.",
     "attack": "Weight-by-weight recomputation in the Kriz model. The V_2 vs V_11 ambiguity resolves to V_2 = Sym^2 H.",
     "proof_steps": "No proof given. Own computation: OK.",
     "hypothesis_ledger": "g large, used only for the irreducibility labels.",
     "cross_statement": "Consistent with C06 (the trivial isotypic part is V_1)."},
    "unclear", "Not formalisable in Mathlib. Informal route: Kriz model with weight bookkeeping.",
    ["checks/C05_weight4_incidence.py"],
    ["'≅' can be read as Gr^W (with a possibly non-split extension) or as an iso of S_3-isotypic local systems. The readings "
     "coincide here because the two summands have different S_3 types."]))

R.append(nd(
    "C06", 0.8,
    ("$R^4f_*\\mathbb Q$ splits into $S_3$-isotypic sub-local systems, trivial part $V_1$ and sign part $V_2$, so there is no "
     "extension issue. Thus $E_2^{3,4}=H^3(M_g,V_1)\\oplus H^3(M_g,V_2)\\otimes\\mathrm{sgn}$. Stably $H^\\bullet(M_g,V_\\lambda)$ "
     "lives in degrees $\\equiv|\\lambda|$ mod 2 (Looijenga), so $H^3(M_g,V_2)=0$. $H^3(M_g,V_1)=\\mathbb Q$ also follows from "
     "$H^\\bullet(M_{\\infty,1})=H^\\bullet(M_\\infty)[\\psi]$ (the $\\psi^2$ class). Hence $E_2^{3,4}\\cong\\mathbb Q$. "
     "Stably $H^7(M_{g,3})=0$ (polynomial ring on even generators), so the class does not survive: it is the source or target "
     "of a differential."),
    {"restate": "E_2^{3,4} = H^3(M_g, R^4) = Q for g >> 0, and the class must die.",
     "attack": "Checked the V_2 contribution (0 by parity) and the sigma_3 count (multiplicity 1).",
     "proof_steps": "C05 + Loo96 + even stable cohomology: OK.",
     "hypothesis_ledger": "g >> 0, used for stability.",
     "cross_statement": "Depends on C05, which was verified."},
    "unclear", "Not formalisable. The informal argument is sound."))

R.append(nd(
    "C07", 0.65,
    ("Totaro's $E_2$ page is $H(\\Sigma^n)[G_{ij}]/\\sim$; $\\mathrm{Mod}(\\Sigma)$ acts on it through $H^1(\\Sigma)$, hence through "
     "$\\mathrm{Sp}_{2g}(\\mathbb Z)$, by an algebraic representation. Since $E_3=E_\\infty$, the induced filtration has algebraic Gr. "
     "The reduction to Gr and $H^\\bullet(H_g,V_\\lambda)$ rests on Corollaries 1.10 and 1.15, whose statements are not in the "
     "excerpt. Given the paper's main results (the hyperelliptic Torelli group acts trivially; Leray degenerates and splits), "
     "the chain is coherent. No checkable defect was found."),
    {"restate": "Gr H(F(Sigma,n)) is an algebraic Sp-rep, and H(H_{g,n}) is determined by it together with H(H_g, V_lambda).",
     "attack": "No concrete instance to attack.",
     "proof_steps": "Totaro SS equivariance: OK. Use of Cor 1.10/1.15: GAP (their statements are absent).",
     "hypothesis_ledger": "Uses the main theorems via the corollaries.",
     "cross_statement": "Cor 1.10/1.15 cannot be checked."},
    "unclear", "Depends on the unstated Corollaries 1.10 and 1.15."))

R.append(nd(
    "C08", 0.65,
    ("Literature survey. The stable cohomology of $M_{\\infty,n}$ is $\\mathbb Q[\\kappa_i,\\psi_j]$ (Madsen–Weiss, Looijenga), "
     "which is tautological. Canning–Larson computed $CH^\\bullet(H_{g,n})$ for $n\\le 2g+6$ and found it tautological. "
     "Attributing the tautological ring to [Tav18] is plausible but cannot be checked from the manuscript. No mathematical "
     "defect is checkable here."),
    {"restate": "Comparative remarks on the stable cohomology and Chow groups of H_{g,n} and M_{g,n}.",
     "attack": "The range n <= 2g+6 matches the Canning–Larson result as recalled.",
     "proof_steps": "Citations only.",
     "hypothesis_ledger": "none",
     "cross_statement": "none"},
    "unclear", "Citation-level. Not formalisable."))

out = os.path.join(A, 'audit', 'adversary_A.json')
json.dump({"reviews": R}, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, len(R))
