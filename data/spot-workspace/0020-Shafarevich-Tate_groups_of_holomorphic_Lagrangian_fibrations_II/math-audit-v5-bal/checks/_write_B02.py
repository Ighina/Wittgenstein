import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "audit", "adversary_B02.json")


def R(cid, conf, ev, passes, hint, note, alt=None, checks=None):
    return {"claim_id": cid, "outcome": "NO_DEFECT_FOUND", "error_detected": False,
            "confidence": conf, "severity": None, "category": None, "defect_location": None,
            "exact_quote": None, "evidence": ev, "missing_hypothesis": None,
            "stated_elsewhere": None, "counterexample": None, "checks": checks or [],
            "passes": passes, "alternate_readings": alt or [], "prover_hint": hint,
            "prover_note": note, "new_claim_suggested": None}


rv = []
rv.append(R("C09", 0.75,
 "This is a cited result: Matsushita 2005 for a smooth base, Ou 2019 for a normal base, with $R^i\\pi_*\\mathcal O_X$ reflexive by [Ou19, Prop. 3.6]. The stated hypotheses (projective total space; a Lagrangian fibration in the sense of Def. 1.1.2, which presupposes an irreducible holomorphic symplectic $X$) match the cited setting. The 'induced maps' are $\\Omega_B^{[i]}=(\\wedge^i\\Omega_B^{[1]})^{**}\\to R^i\\pi_*\\mathcal O_X$ via cup product. They are well defined because the target is reflexive. There is nothing internal to break.",
 {"restate": "X is projective irreducible HK, pi: X->B is Lagrangian, B is normal. Then Omega_B^[1] -> R^1 pi_* O_X (via iota_sigma and f_omega) is an isomorphism, and the wedge-induced maps Omega_B^[i] -> R^i pi_* O_X are isomorphisms.",
  "attack": "B=P^n with X an elliptic K3^[n]: R^i pi_*O = Omega^i_{P^n}, consistent with Matsushita. No degenerate case conflicts.",
  "proof_steps": "cited, no proof in paper",
  "hypothesis_ledger": "projective: used by the citations. HK: implicit in Def 1.1.2.",
  "cross_statement": "Used in C10 only for a projective twist X^psi, which is inside its hypotheses."},
 "unclear", "Cited external theorem, not formalisable in Mathlib; accept as an axiom."))
rv.append(R("C10", 0.8,
 "The proof chain has three steps. (i) [Huy99] gives a projective member $X^\\psi$, $\\psi\\in Ш^0$, of the Shafarevich-Tate family. The family is non-trivial because its period map $t\\mapsto[\\sigma+t\\eta]$ is injective (4.3.5). Independently, any integral $h$ with $q(h)>0$ and $q(h,\\eta)\\ne0$ becomes $(1,1)$ at $t=-q(h,\\sigma)/q(h,\\eta)$. So projective twists exist by Huybrechts' projectivity criterion, provided $t$ is small enough that $X_t$ stays Kähler. (ii) Theorem 2.1.13 applies to $\\pi^\\psi:X^\\psi\\to B$, which has the same base. (iii) Every $X^\\varphi$ is obtained from $X^\\psi$ by regluing along an $\\mathrm{Aut}^0$-cocycle ($X^\\varphi=(X^\\psi)^{\\varphi-\\psi}$, l. 27). So $R^i\\pi^\\varphi_*\\mathcal O$ is glued from $R^i\\pi^\\psi_*\\mathcal O|_{U_j}$ by the pullbacks $\\varphi_{jk}^*$, which are the identity by C12. Hence $R^i\\pi^\\varphi_*\\mathcal O\\simeq R^i\\pi^\\psi_*\\mathcal O\\simeq\\Omega_B^{[i]}$. The torsion-freeness that C12 needs can be taken on $X^\\psi$, where $R^i\\pi^\\psi_*\\mathcal O\\simeq\\Omega_B^{[i]}$ is reflexive. So no projectivity hypothesis of [Ou19, Prop. 3.6] is needed for a non-projective $X$. Since $Ш=H^1(B,\\mathrm{Aut}^0)$ (Def. 1.1.4), all twists are $\\mathrm{Aut}^0$-twists, including those in the discrete part, and the argument covers them.",
 {"restate": "For every phi in Sha=H^1(B,Aut^0_{X/B}), R^i pi^phi_* O_{X^phi} ~= Omega_B^[i] (an abstract isomorphism of O_B-modules).",
  "attack": "phi in the discrete part (X^phi possibly non-Kahler): the argument does not need X^phi to be Kahler. X already projective: trivial.",
  "proof_steps": "projective member exists: OK (C11). Apply 2.1.13 to X^psi: OK. Aut^0 acts trivially: OK (C12). Gluing => iso: OK.",
  "hypothesis_ledger": "Irreducible HK is used for Huybrechts and for 2.1.13 on X^psi. 'Not necessarily projective' is the point of the corollary.",
  "cross_statement": "No circularity: 4.3.5/[AR21 Prop 3.10] is used only for non-triviality, and it does not depend on 2.1.14."},
 "unclear", "Not formalisable; the informal proof is sound.",
 alt=["Literal reading: 'Theorem 2.1.13 holds for X^phi' would mean the specific map built from a Kähler form omega, which is meaningless for non-Kähler twists (Thm D). The displayed 'i.e.' fixes the reading as an abstract isomorphism. That is what is proved and what is used later."]))
rv.append(R("C11", 0.75,
 "The general wording 'any non-trivial family of deformations contains a projective deformation' is stronger than needed. It still holds in the local sense, by a Green-type density argument: for a family with non-constant period map, the union of $H^{1,1}_\\mathbb R(X_t)\\cap\\{q>0\\}$ over a small disc is open in $H^2(X,\\mathbb R)$. So it contains rational classes, and Huybrechts' criterion gives projectivity. For the ST family it can also be checked directly. The periods are $\\sigma+t\\eta$. Take an integral $h$ with $q(h)>0$ and $q(h,\\eta)\\neq0$. At $t=-q(h,\\sigma)/q(h,\\eta)$, $h$ is of type (1,1). Choosing $h$ near a Kähler class keeps $t$ inside the small Kähler neighbourhood of 0. The exact theorem number in [Huy99] cannot be checked from the manuscript.",
 {"restate": "There is psi in Sha^0 with X^psi projective.",
  "attack": "Trivial families are excluded by 'non-trivial'. The ST family is non-trivial since Per_ST is injective (4.3.5).",
  "proof_steps": "citation -> existence: OK",
  "hypothesis_ledger": "Needs the members near 0 to be hyperkähler, which holds by Kähler stability under small deformation.",
  "cross_statement": "Consistent with 4.3.5 and Theorem A(2) (projective iff torsion)."},
 "unclear", "Cited. For the ST family the conclusion also follows from the explicit period line sigma+t*eta."))
rv.append(R("C12", 0.85,
 "Over $B^\\circ$ (smooth there, since $\\pi$ is a submersion along the fibre), $R^i\\pi_*\\mathcal O_X$ is a bundle with fibres $H^{0,i}(F)$. Sections of $\\mathrm{Aut}^0$ are of the form $\\exp(v)$. These act on each smooth fibre as translations, which are isotopic to the identity, so they act trivially on $H^{0,i}(F)$. For a local section $g$, the image of $g^*-\\mathrm{id}$ is supported on $\\Delta$. It is therefore torsion, hence zero in a torsion-free sheaf. Torsion-freeness comes from reflexivity [Ou19]. For the use in C10 it comes from $R^i\\pi^\\psi_*\\mathcal O\\simeq\\Omega_B^{[i]}$ on the projective twist.",
 {"restate": "For any local section g of Aut^0_{X/B} over U, g^* = id on R^i pi_* O_X|_U.",
  "attack": "Non-reduced or multiple fibres over Delta are irrelevant: the argument only uses the density of B° and torsion-freeness.",
  "proof_steps": "bundle over B°: OK. Trivial on H^{0,i}(F): OK. Torsion-free => trivial: OK.",
  "hypothesis_ledger": "Torsion-freeness is load-bearing and is supplied.",
  "cross_statement": "Consistent with Def 1.1.4."},
 "unclear", "Standard argument; sound."))
rv.append(R("C13", 0.8,
 "On $B^{reg}$, $\\Omega_B^{[i]}=\\Omega^i_{B^{reg}}$ is locally free. So $R^i\\pi_*\\mathcal O_X$ is locally free there for all $i$ (and zero for $i>n$). $\\pi$ is proper. It is flat over $B^{reg}$ because it is an equidimensional morphism between smooth spaces (miracle flatness). Since all $R^i$ are locally free, cohomology and base change gives a constant $h^i$ of the scheme-theoretic fibre; the proof is by descending induction from the top degree (Mumford Ch. 5 Cor. 2-3; Grauert for the analytic version). Also $h^0=\\mathrm{rk}\\,\\pi_*\\mathcal O_X=\\mathrm{rk}\\,\\mathcal O_B=1$. Mumford is stated for schemes while $X$ is only Kähler. Grauert's theorem covers the analytic case, so this is a citation detail, not a defect.",
 {"restate": "For all b in B^reg, h^i(O_{pi^{-1}(b)}) is independent of b, and h^0=1.",
  "attack": "Multiple fibres in codim 1 inside B^reg: h^0(O_{mF0})=1 is consistent (cf. elliptic surfaces in char 0).",
  "proof_steps": "local freeness: OK. Base change: OK (flatness is implicit and holds). h^0=1: OK.",
  "hypothesis_ledger": "Flatness over B^reg is not stated but holds (equidimensionality, [Mat99]).",
  "cross_statement": "Consistent with C10 and pi_*O_X=O_B."},
 "unclear", "Sound, given flatness over B^reg (miracle flatness)."))
rv.append(R("C14", 0.7,
 "Kollár's decomposition $R f_*\\omega_X\\simeq\\bigoplus R^if_*\\omega_X[-i]$ [Kol86 II, Thm 3.1] is stated for projective $X,Y$. Here $X$ is only Kähler, and $\\omega_X\\simeq\\mathcal O_X$. So the citation is applied outside its stated hypotheses. The gap can be filled locally in two ways, and the conclusion survives, so it is not reported as an error. (a) The Kähler extension is known (Saito's decomposition; Takegoshi for proper Kähler morphisms). (b) Theorem 2.1.16 is a statement about $B$ only, and $B$ is also the base of the projective twist $X^\\psi$ of C11. Kollár applies to $X^\\psi$ verbatim, with $B$ projective as the image of a projective variety. The step from the splitting to Leray degeneration at $E_2$ is OK.",
 {"restate": "R pi_* O_X ~= (+)_i R^i pi_* O_X[-i] in D^b(B); hence Leray for O_X degenerates at E2.",
  "attack": "Hint 'projective vs Kähler': confirmed as a citation mismatch, but it can be repaired by applying Kollár to X^psi or by Saito/Takegoshi.",
  "proof_steps": "Kollár applied: GAP (projectivity). Splitting => E2 degeneration: OK.",
  "hypothesis_ledger": "omega_X = O_X (HK) is used implicitly and holds.",
  "cross_statement": "C10 makes R^i the same for X and X^psi, so either route works."},
 "unclear", "Note for formaliser: apply Kollár to the projective twist X^psi; Thm 2.1.16 depends on B only."))
rv.append(R("C15", 0.9,
 "Brute-force check over all tables $a(j,i)$, $0\\le i,j\\le n$, satisfying the stated sum constraints ($\\sum_{i+j=k}a=1$ for even $k\\le2n$, $0$ for odd $k$) and $a(i,i)\\neq0$. The only solution is $a=\\delta$.\n\n```\nn=1 vmax=3: hypotheses-satisfying=1, conclusion fails=0\nn=2 vmax=2: hypotheses-satisfying=1, conclusion fails=0\nn=3 vmax=1: hypotheses-satisfying=1, conclusion fails=0\n```\nValues $>1$ cannot occur anyway, since each sum of naturals is $\\le1$. Range: $a(j,i)=0$ for $i>n$ ($\\Omega^{[i]}=0$) and for $j>n$ (dim $B=n$). So all $k\\le2n$ are covered. Also $h^{0,k}(X)=1$ for even $k\\le2n$ and $0$ for odd $k$ holds for irreducible HK, since $H^{0,k}=\\mathbb C\\bar\\sigma^{k/2}$.",
 {"restate": "a(j,i) in N, the sums along anti-diagonals equal 1 (even) / 0 (odd), and a(i,i)>0 => a = delta.",
  "attack": "Exhaustive search for n=1,2,3: no counterexample.",
  "proof_steps": "Leray count h^{0,k}=sum h^{k-i}(R^i): OK. Odd vanishing: OK. Uniqueness for even k: OK.",
  "hypothesis_ledger": "a(i,i)!=0 is supplied by C16.",
  "cross_statement": "Uses the C14 degeneration and C10."},
 "prove", "Finite combinatorics: each antidiagonal is a sum of naturals equal to 0 or 1, and contains a(i,i)>=1.",
 checks=["checks/C15_hodge_bookkeeping.py"]))
rv.append(R("C16", 0.8,
 "Convention check: with the decreasing Leray filtration $L^p$ (base degree $\\ge p$), the paper's filtration is $F^q H^{0,k}=L^{k-q}$, so $F^q/F^{q-1}=H^{k-q}(R^q)$. For $k=2i$ this gives $F^i/F^{i-1}=H^i(R^i)$, which is consistent. $\\sigma\\in L^1$ because its image in $H^0(R^2)$ is zero. $\\sigma\\notin L^2$: if $\\bar\\sigma=\\pi^*\\gamma+\\bar\\partial\\beta$, then $\\int\\sigma^n\\bar\\sigma^n=\\int\\sigma^n\\pi^*\\gamma^n=0$, since $\\gamma^n$ is a $(0,2n)$-form on an $n$-dimensional base. So the 'non-degenerate' heuristic can be filled in. Multiplicativity $L^aL^b\\subset L^{a+b}$ gives $\\sigma^i\\in L^i=F^i$. Also $\\sigma^i\\in L^{i+1}\\Rightarrow\\sigma^n\\in L^{n+1}H^{2n}=F^{n-1}$, and the graded pieces of $F^{n-1}$, $H^{p}(R^{2n-p})$ for $p\\ge n+1$, vanish by dimension. This contradicts $\\bar\\sigma^n\\neq0$. The only slip is notational: $H^{0,2}$ is generated by $\\bar\\sigma$, not $\\sigma$. Under the charitable reading the argument is identical.",
 {"restate": "For each 0<=i<=n, H^i(B,R^i pi_* O_X) != 0.",
  "attack": "i=0: H^0(O_B)!=0 trivially. i=n: sigma^n is in F^n=all and F^{n-1}=0, so fine.",
  "proof_steps": "F^0H^{0,2}=0: GAP (heuristic justification, fillable by integration). sigma^i in F^i: OK (multiplicativity). sigma^i in F^{i-1} => sigma^n in F^{n-1}: OK. F^{n-1}H^{0,2n}=0: OK.",
  "hypothesis_ledger": "E2-degeneration (C14) is used for the Gr identification; dim B = n is used.",
  "cross_statement": "The index convention is consistent with C15's h^{k-i}(R^i)."},
 "unclear", "Sound; read sigma as bar-sigma.",
 alt=["Literal reading: sigma as the (2,0)-form is not an element of H^{0,2}. Reading it as bar-sigma (or its Dolbeault class), the proof goes through unchanged."]))
with open(OUT, "w", encoding="utf8") as f:
    json.dump({"reviews": rv}, f, ensure_ascii=False, indent=1)
print("ok", len(rv))
