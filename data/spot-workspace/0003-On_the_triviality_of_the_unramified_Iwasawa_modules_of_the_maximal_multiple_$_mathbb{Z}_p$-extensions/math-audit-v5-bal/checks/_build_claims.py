"""Build audit/claims.json for paper 0003 (orchestrator helper; key quotes are extracted
from the paper lines, never retyped)."""
from __future__ import annotations
import json, sys
from pathlib import Path

AD = Path(__file__).resolve().parent.parent
PAPER = AD.parent / "paper.md"
LINES = PAPER.read_text(encoding="utf-8").split("\n")


def kq(line: int, frag: str) -> str:
    t = LINES[line - 1]
    if frag not in t:
        sys.exit(f"key quote fragment not on line {line}: {frag!r}\n  line: {t[:300]!r}")
    return frag


C = []


def add(cid, label, typ, loc, sl, pl, quote, restate, assumptions, defs, deps, cited, strat,
        formal, fnote, target, errpot):
    C.append({
        "claim_id": cid, "label": label, "type": typ, "location": loc,
        "statement_lines": sl, "proof_lines": pl, "key_quote": quote,
        "restatement": restate, "assumptions": assumptions, "definitions": defs,
        "depends_on": deps, "cited_results": cited, "proof_strategy": strat,
        "formalizable": formal, "formalizability_note": fnote,
        "verification_target": target, "error_potential": errpot,
    })


STD = ["stated: p odd prime (l. 28, 58)", "stated: k CM-field, p splits completely in k (l. 28)",
       "stated: Leopoldt's conjecture for k and p (l. 28)"]
S24 = STD + ["stated: conditions (I)(II)(III) of §2.4 (l. 242-244): A(k)=D(k), dim A(k)/p <= 2, X(k_cyc) = Z_p^{[k:Q]/2}, L(k_cyc) = k~"]
NOMATHLIB = "Requires Iwasawa modules, multiple Z_p-extensions, class field theory: absent from Mathlib."
GRP3 = "Gal(k~/k) = <gamma,x,y> written multiplicatively, i.e. the free Z_p-module Z_p^3 with basis (gamma,x,y); sigma|_k acts Z_p-linearly."
GRP4 = "Gal(k~/k) = <gamma,x,y,z> = free Z_p-module with basis (gamma,x,y,z) (Lemma 4.1.4); J = (sigma|_k)^3 acts linearly with J(x)=x^{-1}, J(y)=y^{-1}, J(z)=z^{-1}."

# ---------------------------------------------------------------- §1 main theorem
add("C01", "Theorem 1.1.1 (degree bound)", "THEOREM", "1.1 Main theorem", [37, 38], [232, 232],
    kq(38, "If \\(X(\\tilde{k}) = 0\\), then \\([k : \\mathbb{Q}] \\leq 6\\)"),
    "For p odd, k a CM-field in which p splits completely and Leopoldt holds: X(k~)=0 implies [k:Q] <= 6.",
    STD, ["X(k~): Galois group of the maximal unramified abelian p-extension of k~ (l. 28, 58)"],
    ["C14"], ["[8, Lemma 3.9]", "[14, Theoreme 10(i)]"], "Quoted from [8]/[14] via Prop. 2.4.1(i).",
    "NO", NOMATHLIB, "citation", ["cited result's hypotheses may differ (Leopoldt, splitting)"])
add("C02", "Theorem 1.1.1 (I)", "THEOREM", "1.1 Main theorem", [40, 40], [240, 240],
    kq(40, "if and only if \\(X(k_{\\mathrm{cyc}}) \\simeq \\mathbb{Z}_p\\)"),
    "If [k:Q]=2 (imaginary quadratic, p split): X(k~)=0 iff X(k_cyc) ~= Z_p.",
    STD, [], ["C19"], [], "Central class field theory (Prop 2.2.1) with H_2(Z_p)=0, and Lemma 2.1.3.",
    "NO", NOMATHLIB, "informal", ["Nakayama step; L(k_cyc)=k~ equivalence"])
add("C03", "Theorem 1.1.1 (II)", "THEOREM", "1.1 Main theorem", [41, 45], [410, 421],
    kq(41, "all of the following conditions (i)(ii)(iii)(iv) hold"),
    "If [k:Q] in {4,6}: X(k~)=0 iff (i) A(k) trivial or cyclic, (ii) A(k)=D(k), (iii) X(k_cyc) ~= Z_p^{[k:Q]/2}, (iv) no non-trivial p-extension of k unramified outside S and completely decomposed at every prime of T, with S,T as defined at l. 32-33.",
    STD + ["S,T defined from an unspecified labelling of the primes above p (l. 32-33)"],
    ["A(k), D(k) (l. 28)", "S, T (l. 32-33)"],
    ["C14", "C16", "C17", "C18", "C32", "C33", "C44", "C62", "C78", "C89", "C51", "C47"], [],
    "Reduce to (I)(II)(III) of §2.4 via Prop 2.4.1, then degree-4 (§3) and degree-6 (§4) case analysis in parameters a,b(,c).",
    "NO", NOMATHLIB + " Also: T is defined via an unspecified labelling p1,p2,p3 of the primes.",
    "informal", ["condition (iv) depends on which primes are put in T (labelling)", "case split completeness"])
add("C04", "Theorem 1.1.1 (remark: (iv) redundant for degree 4, A(k) cyclic)", "THEOREM", "1.1 Main theorem",
    [47, 47], [419, 420], kq(47, "if (i)(ii)(iii) hold then (iv) also does"),
    "If [k:Q]=4 and A(k) is (non-trivial) cyclic, then (i)(ii)(iii) imply (iv).",
    STD, [], ["C30", "C44"], [], "In parameters: A(k) cyclic forces a+b != 0 mod p (and analogue for the (2,2) case).",
    "NO", NOMATHLIB, "informal", ["the (2,2)-extension case (§3.2) is only sketched (Table 1 missing)"])
add("C05", "Remark 1.1.2 (p=3, degree 6, A(k) cyclic: (iv) redundant)", "PROPOSITION", "1.1 Main theorem",
    [50, 50], [1099, 1105], kq(50, "if (i)(ii)(iii) hold then (iv) also does. Therefore, similar"),
    "If p=3, [k:Q]=6 and A(k) is cyclic, then (i)(ii)(iii) imply (iv).",
    STD, [], ["C79"], ["[26]"], "Remark 4.3.2: the case a+b = 0 mod 3 is incompatible with A(k) cyclic.",
    "NO", NOMATHLIB, "informal", ["Remark 4.3.2 algebra"])

# ---------------------------------------------------------------- §2.1
add("C06", "Lemma 2.1.2", "LEMMA", "2.1 Notation", [72, 72], None,
    kq(72, "Then G is abelian if and only if the action is trivial."),
    "G pro-p, H normal abelian closed subgroup, G/H ~= Z_p. Then G is abelian iff G/H acts trivially on H by conjugation.",
    ["G/H is Z_p-cyclic (procyclic)"], [], [], ["well known"],
    "If action trivial, G = <H, g~> with g~ commuting with H, hence abelian.",
    "PARTIALLY", "Profinite groups/Z_p-cyclicity not in Mathlib in usable form; a discrete analogue (G/H infinite cyclic) is formalizable.",
    "informal", ["needs G/H procyclic, not just abelian"])
add("C07", "Lemma 2.1.3", "LEMMA", "2.1 Notation", [74, 74], [76, 76],
    kq(74, "Then F̃/F∞ is an unramified abelian p-extension."),
    "If p splits completely in F and F_inf/F is a Z_p-extension in which every prime above p ramifies, then F~/F_inf is unramified (F~ subset L(F_inf)).",
    ["p splits completely in F"], [], [], ["[14, Lemme 4]", "[6, §2]"], "Class field theory.",
    "NO", NOMATHLIB, "citation", ["requires completely split p so local Z_p-extensions have rank 2"])
add("C08", "Corollary 2.1.4", "COROLLARY", "2.1 Notation", [78, 78], [80, 80],
    kq(78, "there exists a surjection X(F∞) ↠ Zₚ^{⊕r₂(F)}"),
    "Under Lemma 2.1.3's hypotheses, X(F_inf) surjects onto Z_p^{r2(F)} as a Lambda-module with trivial action.",
    ["as Lemma 2.1.3"], [], ["C06", "C07"], [], "X(F_inf) ->> Gal(F~/F_inf), trivial action by Lemma 2.1.2, rank >= r2.",
    "NO", NOMATHLIB, "informal", ["rank Gal(F~/F_inf) >= r2(F) without Leopoldt"])
add("C09", "Lemma 2.1.5", "LEMMA", "2.1 Notation", [82, 82], [84, 88],
    kq(82, "Then, L/F is a Galois extension."),
    "K/F Galois, H normal in Gal(K/F); L subset L(K) with Gal(L/K) ~= X(K)_H. Then L/F is Galois.",
    [], [], ["C06"], [], "Gal(L(K)/L) = [X(K), Gal(L(K)/K^H)] is normal in Gal(L(K)/F).",
    "NO", NOMATHLIB, "informal", ["identification of Gal(L(K)/L) with the commutator"])

# ---------------------------------------------------------------- §2.2
add("C10", "Proposition 2.2.1", "PROPOSITION", "2.2 Central class field theory", [100, 113], None,
    kq(107, "Then we have the exact sequence"),
    "Central class field theory exact sequence (E(F) cap N A^x) (x) Z_p -> K(G) -> X(L(K))_G -> 0.",
    ["K/F finite abelian p-extension"], ["K(G) (l. 104)"], [], ["[4, Prop 3.6, (3.24), Thm 3.11]"],
    "Quoted from Froehlich.", "NO", NOMATHLIB, "citation", ["extension to infinite K/F by limits (l. 118)"])
add("C11", "Remark 2.2.2 / derivation before Cor. 2.2.3", "PROOF_STEP", "2.2 Central class field theory",
    [116, 118], None, kq(118, "then the induced map \\( E(F) \\to A(F) \\wedge_{\\mathbb{Z}_p} A(F) \\) is surjective"),
    "If K=F and X(L(F))=0, then E(F) (x) Z_p surjects onto H_2(X(F),Z_p) ~= A(F) wedge A(F).",
    [], [], ["C10"], [], "Specialise (2.2) to K=F; H_2 of a finite abelian p-group is its exterior square.",
    "NO", NOMATHLIB, "informal", ["H_2(A,Z_p) ~= A wedge A for finite abelian A"])
add("C12", "Corollary 2.2.3", "COROLLARY", "2.2 Central class field theory", [120, 127], [118, 118],
    kq(124, "\\dim_{\\mathbb{F}_p} A(F)/p \\leq \\frac{1 + \\sqrt{1 + 8(r_1(F) + r_2(F) + \\nu - 1)}}{2},"),
    "If X(L(F))=0 then d := dim_Fp A(F)/p <= (1+sqrt(1+8(r1+r2+nu-1)))/2, nu = 1 iff mu_p subset F.",
    [], ["nu (l. 127)"], ["C11", "C15"], ["Dirichlet unit theorem"],
    "dim (A/p wedge A/p) = d(d-1)/2 <= dim E(F)/p = r1+r2-1+nu, then solve the quadratic.",
    "NO", NOMATHLIB + " The arithmetic step is split off as C15.", "informal", ["off-by-one in unit rank", "nu term"])
add("C13", "(2.3)/(2.4): K(G)=0 iff Phi surjective", "PROOF_STEP", "2.2 Central class field theory",
    [129, 157], None, kq(151, "we see that \\( K(G) = 0 \\) if and only if"),
    "With minimal presentations, H_2(G) ~= R cap [F,F]/[R,F] (Hopf), and K(G)=0 iff Phi is surjective.",
    [], [], ["C10"], ["Hopf formula"], "Hochschild-Serre / Hopf.", "NO", NOMATHLIB, "informal", [])
add("C14", "Proposition 2.4.1 (i)", "PROPOSITION", "2.4 Narrowing down", [225, 227], [232, 232],
    kq(227, "(i) \\([k:\\mathbb{Q}] \\leq 6\\)."),
    "Under STD hypotheses, X(k~)=0 implies [k:Q] <= 6.", STD, [], [], ["[8, Lemma 3.9]", "[14, Theoreme 10(i)]"],
    "Cited.", "NO", NOMATHLIB, "citation", [])
add("C15", "Corollary 2.2.3 arithmetic (quadratic bound)", "DERIVATION", "2.2 Central class field theory",
    [121, 127], [118, 118], kq(121, "If \\( X(L(F)) = 0 \\), then"),
    "For natural numbers d, r: if d(d-1)/2 <= r then d <= (1+sqrt(1+8r))/2 (r = r1+r2+nu-1).",
    ["r1+r2+nu-1 >= 0"], [], [], [], "Solve d^2-d-2r <= 0.", "PARTIALLY", "Lean statement of the quadratic-solving step alone was judged a sub-step (SUB_STEP) by the statement auditor; the dimension counts need number theory. Retargeted to informal.", "informal",
    ["inequality direction", "r1+r2+nu-1 vs r1+r2+nu"])
add("C16", "Proposition 2.4.1 (ii)", "PROPOSITION", "2.4 Narrowing down", [228, 228], [232, 238],
    kq(228, "(ii) \\(\\dim_{\\mathbb{F}_p} A(k)/pA(k) \\leq 2\\)."),
    "Under STD hypotheses and X(k~)=0, dim_Fp A(k)/p <= 2.", STD, [], ["C12", "C14", "C98"],
    [], "X(k~)=0 => X(L(k))=0; Cor 2.2.3 with r1=0, r2=[k:Q]/2, nu=0, and [k:Q]<=6.",
    "NO", NOMATHLIB, "informal", ["X(L(k))=0 deduction", "nu=0"])
add("C98", "Proposition 2.4.1 (ii) numeric bound", "INEQUALITY", "2.4 Narrowing down", [234, 238], [232, 232],
    kq(235, "\\dim_{\\mathbb{F}_p} A(k)/pA(k) \\leq \\frac{1+\\sqrt{4[k: \\mathbb{Q}]-7}}{2} < 3"),
    "With r1=0, r2=n/2, nu=0 (n=[k:Q] even, 2<=n<=6): 1+8(r1+r2+nu-1) = 4n-7 and (1+sqrt(4n-7))/2 < 3; hence any natural d below it is <= 2.",
    ["n=[k:Q] even, n<=6 (Prop 2.4.1(i))"], [], ["C15"], [], "Substitute and evaluate.", "YES", "", "lean",
    ["4n-7 vs 4n-3", "strictness"])
add("C17", "Proposition 2.4.1 (iii)", "PROPOSITION", "2.4 Narrowing down", [229, 229], [232, 232],
    kq(229, "(iii) \\(A(k) = D(k)\\)."), "Under STD and X(k~)=0, A(k)=D(k).", STD, [], [],
    ["[25, Proposition 4.3]"], "Cited.", "NO", NOMATHLIB, "citation", [])
add("C18", "Proposition 2.4.1 (iv)", "PROPOSITION", "2.4 Narrowing down", [230, 230], [232, 232],
    kq(230, "in other words, \\(L(k_{\\mathrm{cyc}}) = \\widetilde{k}\\)"),
    "Under STD and X(k~)=0, X(k_cyc) ~= Z_p^{[k:Q]/2} with trivial action, i.e. L(k_cyc)=k~.", STD, [],
    ["C07"], [], "Lemma 2.1.3 gives k~ subset L(k_cyc); X(k~)=0 forces equality.", "NO", NOMATHLIB, "informal", [])
add("C19", "Imaginary quadratic case (proof of Thm 1.1.1(I))", "PROOF_STEP", "2.4 Narrowing down", [240, 240], None,
    kq(240, "It is known that in the case where \\(k\\) is an imaginary quadratic field"),
    "For k imaginary quadratic (p split): X(k~)=0 iff X(k_cyc) ~= Z_p.", STD, [], ["C10", "C07"], [],
    "Z_p wedge Z_p = 0 so K=0; converse via L(k_cyc)=k~.", "NO", NOMATHLIB, "informal", [])
add("C20", "mu=0 and X(k_cyc^+)=0 under (I)-(III)", "PROOF_STEP", "2.4 Narrowing down", [246, 246], None,
    kq(246, "so \\(X(k_{\\mathrm{cyc}}^+)\\simeq X(k_{\\mathrm{cyc}})^{+}=0\\)"),
    "Under (I)-(III): mu(k_cyc/k)=0 and X(k_cyc^+)=0; complex conjugation acts on X(k_cyc) as -1.", S24, [], ["C18"], [],
    "Leopoldt for k^+ makes k_cyc^+ the unique Z_p-extension.", "NO", NOMATHLIB, "informal", [])

# ---------------------------------------------------------------- §2.3
add("C21", "Lemma 2.3.1", "LEMMA", "2.3 Complex conjugation", [163, 169], [171, 185],
    kq(169, "is trivial."),
    "k CM without mu_p, k_inf/k Z_p-ext with Gal(k/k+) acting, primes above p non-split in k_inf/k: Gal(k/k+) acts trivially on Coker(lim D(k_n) -> X(k_inf)^Gamma).",
    ["k does not contain mu_p", "primes above p non-split in k_inf/k"], [], [], ["[25, Lemma 4.1]", "[30, Thm 4.12]"],
    "Exact sequence (2.5); unit index prime to p; projective limit.", "NO", NOMATHLIB, "informal",
    ["lim i_n(A(k)) = 0 claim", "norm commutes with J"])
add("C22", "Corollary 2.3.2", "COROLLARY", "2.3 Complex conjugation", [189, 192], [196, 200],
    kq(191, "X'(k_{\\mathrm{cyc}})^- \\simeq (X(k_{\\mathrm{cyc}})/X(k_{\\mathrm{cyc}})^\\Gamma)^-."),
    "X'(k_cyc)^- ~= (X(k_cyc)/X(k_cyc)^Gamma)^-.", ["as Lemma 2.3.1"], [], ["C21"], [], "Minus parts of Lemma 2.3.1.",
    "NO", NOMATHLIB, "informal", ["exactness of minus-part functor (p odd)"])
add("C23", "Corollary 2.3.3", "COROLLARY", "2.3 Complex conjugation", [208, 213], [217, 221],
    kq(213, "and it is trivial."),
    "If p splits completely in k, primes above p are non-split and ramified in k_inf/k, and X(k~)=0, then Gal(k/k+) acts trivially on X'(k_inf).",
    ["(i),(ii) l. 210-211"], [], ["C07", "C21"], [], "k~ = L(k_inf) so X(k_inf) = X(k_inf)^Gamma; Lemma 2.3.1.",
    "NO", NOMATHLIB, "informal", ["X(k_inf)=X(k_inf)^Gamma from k~ = L(k_inf)"])

# ---------------------------------------------------------------- §3.1
add("C24", "Lemma 3.1.1", "LEMMA", "3.1 Degree 4, cyclic or non-Galois", [265, 265], [267, 267],
    kq(265, "are distinct."),
    "The four primes p, q, p-bar, q-bar of k above p (norms of P, sigma P, sigma^2 P, sigma^3 P) are distinct.",
    ["Delta = Z/4 or D_8, sigma^2 complex conjugation"], [], [], [], "Uniqueness of factorisation; Gal(F/k) has order 2.",
    "PARTIALLY", "Group-theoretic core is finite (D_8) but the norm/ideal part needs number fields.", "informal", [])
add("C25", "Lemma 3.1.2", "LEMMA", "3.1 Degree 4, cyclic or non-Galois", [271, 275], [277, 283],
    kq(274, "\\sigma|_k(D_\\mathfrak{p}) = D_\\mathfrak{q},\\quad \\sigma|_k(D_\\mathfrak{q}) = D_{\\overline{\\mathfrak{p}}}"),
    "sigma|_k acts on Gal(k~/k) and X(k~), sending D_p -> D_q -> D_pbar -> D_qbar.", S24, [], ["C17"], [],
    "Transport via F and canonical isomorphisms of decomposition groups.", "NO", NOMATHLIB, "informal",
    ["well-definedness of sigma|_k action when k/Q is non-Galois"])
add("C26", "Lemma 3.1.3", "LEMMA", "3.1 Degree 4, cyclic or non-Galois", [287, 297], [299, 322],
    kq(287, "Then there are some \\(x, y \\in X(k_{\\mathrm{cyc}})\\) and \\(a, b \\in \\mathbb{Z}_p\\) such that"),
    "There are x,y in X(k_cyc), a,b in Z_p with Gal(k~/k)=<gamma,x,y>, X(k_cyc)=<x,y>, D_p=<gamma>x<x>, D_q=<gamma x^a y^b>x<y>, D_pbar=<gamma x^{a-b}y^{a+b}>x<x^{-1}>, D_qbar=<gamma x^{-b}y^a>x<y^{-1}>.",
    S24, [], ["C25", "C22", "C20", "C27"], [], "Apply sigma|_k repeatedly; X'(k_cyc)=0.", "NO", NOMATHLIB, "informal", [])
add("C27", "Lemma 3.1.3 orbit computation", "DERIVATION", "3.1 Degree 4, cyclic or non-Galois", [292, 293], [299, 317],
    kq(293, "D_{\\overline{p}} = \\langle \\gamma x^{a-b} y^{a+b}\\rangle \\times \\langle x^{-1}\\rangle"),
    "Let s be the Z_p-linear endomorphism of Z_p^3 (basis gamma,x,y) with s(x)=y, s(y)=x^{-1} and s(gamma)=gamma x^a y^b. Then s^2(gamma)=gamma x^{a-b}y^{a+b}, s^3(gamma)=gamma x^{-b}y^a.",
    [GRP3, "(sigma|_k)^2 acts on X(k_cyc) as -1 (l. 299)"], [], [], [], "Iterate the linear map.", "YES", "", "lean",
    ["sign of b in exponents"])
add("C28", "Remark 3.1.4 (ii)", "PROOF_STEP", "3.1 Degree 4, cyclic or non-Galois", [326, 330], [332, 332],
    kq(329, "a \\neq 0,\\ b \\neq 0,\\ a+b \\neq 0."),
    "a != 0, b != 0, a+b != 0 in Z_p.", S24, [], ["C26"], ["[7, Lemma 3]"],
    "Otherwise a Z_p-extension unramified outside two conjugate primes is infinitely decomposed somewhere, contradicting [7].",
    "NO", NOMATHLIB, "informal", ["b=0 case: is the subgroup argument the right one?"])
add("C29", "Corollary 3.1.5", "COROLLARY", "3.1 Degree 4, cyclic or non-Galois", [334, 338], [340, 368],
    kq(336, "(i) \\( A(k) = 0 \\iff a^2 + b^2 \\not\\equiv 0 \\pmod{p} \\)"),
    "A(k) ~= coker of A=[[1,0,0],[0,a,b],[0,-b,a]] over Z_p; hence A(k)=0 iff a^2+b^2 != 0 mod p; A(k) cyclic (non-trivial) iff a,b != 0 and a^2+b^2 = 0 mod p; dim A(k)/p = 2 iff a = b = 0 mod p.",
    S24, [], ["C26"], [], "Rank of A mod p.", "PARTIALLY",
    "The identification of A(k) with the cokernel is number theory; the rank trichotomy is finite linear algebra.",
    "python", ["inertia of p-bar omitted from the presentation (it is redundant)"])
add("C30", "Cor 3.1.5 consequence: A(k) cyclic => a+b != 0 mod p", "DERIVATION", "3.1 Degree 4, cyclic or non-Galois",
    [419, 421], None, kq(419, "then we can easily check a + b ≢ 0 mod p by Corollary 3.1.5"),
    "For p odd prime and a,b in Z/p: if a != 0, b != 0 and a^2+b^2 = 0 then a+b != 0; and if a=b=0 then a+b=0.",
    ["p odd"], [], ["C29"], [], "If b = -a then 2a^2 = 0 forces a = 0.", "YES", "", "lean", ["p=2 excluded"])
add("C31", "Lemma 3.1.6", "LEMMA", "3.1 Degree 4, cyclic or non-Galois", [376, 376], [378, 406],
    kq(376, "Then \\(\\mathcal{K}(G) = 0\\) if and only if \\( a + b \\not\\equiv 0 \\pmod{p} \\)."),
    "K(G)=0 iff a+b != 0 mod p; via presentation matrix K = [[1,0,0],[0,1,a],[-1,0,a+b],[0,-1,b]] in basis [gamma,x],[gamma,y],[x,y], obtained from commutator expansions modulo [R,F].",
    S24, [], ["C13", "C26"], [], "Commutator bilinearity modulo [R,F]; rank of K mod p.", "PARTIALLY",
    "Commutator calculus modulo [R,F] is bilinear-alternating; modelled in Lambda^2 of Z_p^3.", "python",
    ["sign errors in commutator expansions", "rank condition"])
add("C32", "Proposition 3.1.7", "PROPOSITION", "3.1 Degree 4, cyclic or non-Galois", [412, 412], [446, 468],
    kq(412, "Then \\(X(\\tilde{k})\\) is trivial if and only if \\(a+b \\not\\equiv 0 \\pmod{p}\\)."),
    "For k of degree 4 (cyclic or non-Galois CM) with (I)-(III): X(k~)=0 iff a+b != 0 mod p.", S24, [],
    ["C31", "C10", "C34", "C36", "C40"], [], "Sufficiency: K(G)=0. Necessity: construct k_inf with J = -1 on a quotient of X'(k_inf), contradict Cor 2.3.3.",
    "NO", NOMATHLIB, "informal", [])
add("C33", "Reduction of Thm 1.1.1(II) to Prop 3.1.7 (degree 4)", "DERIVATION", "3.1 Degree 4, cyclic or non-Galois",
    [415, 421], None, kq(415, "Since ⟨Dₚ, Dₚ⟩ = ⟨γ, x, y^{a+b}⟩ by Lemma 3.1.3"),
    "<D_p, D_pbar> = <gamma, x, y^{a+b}>, so condition (iv) for degree 4 is equivalent to a+b != 0 mod p.", S24, [],
    ["C26", "C29"], [], "Join of subgroups.", "PARTIALLY", "subgroup join is linear algebra; (iv) equivalence is class field theory.",
    "python", [])
add("C34", "Lemma 3.1.8", "LEMMA", "3.1 Degree 4, cyclic or non-Galois", [425, 427], [429, 444],
    kq(426, "Then k_∞/k is a ℤ_p-extension such that p is non-split and ramifies."),
    "k_inf <-> <gamma x^a, x y^{-1}> is a Z_p-extension in which all primes above p are non-split and ramified, and J acts on Gal(k_inf/k) as -1.",
    S24, [], ["C26", "C28", "C35"], [], "Explicit subgroup computations.", "PARTIALLY",
    "Ramification/splitting translate to subgroup joins; linear algebra parts checked in C35 and by python.", "python", [])
add("C35", "Lemma 3.1.8 J-computation", "DERIVATION", "3.1 Degree 4, cyclic or non-Galois", [431, 431], [429, 433],
    kq(431, "J(γ x^a) = γ x^a · x^{-a-b} y^{a+b} ∈ ⟨γ x^a, x y^{-1}⟩."),
    "With J = s^2 (s as in C27): J(gamma x^a) = gamma x^a * x^{-a-b} y^{a+b}, and this lies in the Z_p-span of gamma x^a and x y^{-1}.",
    [GRP3], [], ["C27"], [], "Direct computation.", "YES", "", "lean", ["sign of exponents"])
add("C36", "Necessity in Prop 3.1.7 (J acts as -1 on Gal(L'/k_inf))", "PROOF_STEP", "3.1 Degree 4, cyclic or non-Galois",
    [446, 468], None, kq(468, "as \\(-1\\). This is a contradiction."),
    "If a+b = 0 mod p and X(k~)=0: with n=ord_p(a+b), an unramified cyclic L'/k_inf of degree p^n in which p splits exists, and J acts on Gal(L'/k_inf) as -1, contradicting Cor 2.3.3.",
    S24, [], ["C34", "C23", "C28"], [], "Construction via P_n, Q_n.", "NO", NOMATHLIB, "informal",
    ["Gal(L'/k~) vs Gal(L'/k_inf) notation (l. 468)", "n>0 needed"])
add("C37", "Lemma 3.1.9", "LEMMA", "3.1.3 Alternative proof", [489, 489], [503, 503],
    kq(489, "The module \\( X(k^{(1)}) \\) is trivial."), "X(k^(1)) = 0.", S24, [], ["C26"], ["[12, Cor 3.3]"],
    "Maximal abelian-over-k subfield of L(k^(1)) is k^(1); Nakayama.", "NO", NOMATHLIB, "informal", [])
add("C38", "Lemma 3.1.10", "LEMMA", "3.1.3 Alternative proof", [505, 505], [507, 507],
    kq(505, "The module \\(X(k^{(2)})\\) is trivial."), "X(k^(2)) = 0.", S24, [], ["C37"], [],
    "q totally inert in k^(1)/k; one totally ramified prime in k^(2)/k^(1).", "NO", NOMATHLIB, "informal", [])
add("C39", "Lemma 3.1.11", "LEMMA", "3.1.3 Alternative proof", [511, 511], [513, 517],
    kq(511, "\\(L_2/N_p\\) is abelian."), "L_2/N_p is abelian.", S24, [], ["C38", "C06"], ["[18]", "[12]", "[7]"],
    "Inertia subgroups inject into Gal(k~/k^(2)), on which Gal(k^(2)/N_p) acts trivially.", "NO", NOMATHLIB, "informal", [])
add("C40", "§3.1.3 conclusion: a+b != 0 => X(k~)=0", "PROOF_STEP", "3.1.3 Alternative proof", [519, 531], None,
    kq(531, "This completes the proof."),
    "If a+b != 0 mod p then X(k~)_{Gal(k~/k)} = 0, hence X(k~)=0.", S24, [], ["C39", "C06", "C18"], [],
    "C_{k~/k} is abelian unramified over k_cyc, so equals k~.", "NO", NOMATHLIB, "informal", [])

# ---------------------------------------------------------------- §3.2
add("C41", "Lemma 3.2.1", "LEMMA", "3.2 Degree 4, (2,2)-extension", [548, 562], [564, 577],
    kq(548, "Then there are some \\( x, y \\in X(k_{\\mathrm{cyc}}) \\) and \\( a, b \\in \\mathbb{Z}_p \\) such that"),
    "For k a totally imaginary (2,2)-extension: D_p=<gamma>x<x>, D_pbar=<gamma x^{a+b}y^{b-a}>x<x^{-1}>, D_q=<gamma x^a y^{-a}>x<y>, D_qbar=<gamma x^b y^b>x<y^{-1}>.",
    S24, [], ["C42", "C20"], [], "As Lemma 3.1.3, with sigma, tau of order 2.", "NO", NOMATHLIB, "informal", [])
add("C42", "Lemma 3.2.1 computation", "DERIVATION", "3.2 Degree 4, (2,2)-extension", [572, 575], [564, 576],
    kq(572, "which yield \\( c = -a \\) and \\( d = b \\)"),
    "Let s,t be commuting Z_p-linear involutions of Z_p^3 (basis gamma,x,y) with s(x)=y, s(y)=x, t(x)=y^{-1}, t(y)=x^{-1}, s(gamma)=gamma x^a y^c, t(gamma)=gamma x^b y^d. Then s^2=id forces c=-a, t^2=id forces d=b, and st(gamma)=gamma x^{a+b} y^{b-a}.",
    [GRP3, "J = sigma tau acts on X(k_cyc) as -1"], [], [], [], "Compute.", "YES", "", "lean", [])
add("C43", "Remark 3.2.2", "PROOF_STEP", "3.2 Degree 4, (2,2)-extension", [579, 579], None,
    kq(579, "we have \\( a \\neq 0, b \\neq 0, a-b \\neq 0 \\)"), "a != 0, b != 0, a-b != 0.", S24, [],
    ["C41"], ["[7, Lemma 3]"], "As Remark 3.1.4.", "NO", NOMATHLIB, "informal", [])
add("C44", "Degree-4 (2,2) case of the main theorem (Table 1, not reproduced)", "PROOF_STEP", "3.2 Degree 4, (2,2)-extension",
    [581, 581], None, kq(581, "In a similar way as in §3.1, we can prove the main theorem in this case."),
    "The main theorem in the (2,2) case follows as in §3.1 (objects listed in Table 1, which is absent from the manuscript text).",
    S24, [], ["C41", "C43"], [], "Analogy with §3.1.", "NO", "Table 1 is missing from the manuscript; argument only sketched.",
    "informal", ["Table 1 missing"])

# ---------------------------------------------------------------- §4.1
add("C45", "Lemma 4.1.1", "LEMMA", "4.1 Degree 6 setup", [585, 602], None,
    kq(585, "Then \\(\\Delta\\) is isomorphic to one of the following groups:"),
    "Galois group of the Galois closure of a sextic CM field is Z/6, D_12, (Z/2)^3 x| Z/3 or (Z/2)^3 x| S_3.",
    [], [], [], ["[2, §5.1.2]", "[1, Prop 2.1]"], "Cited.", "NO", NOMATHLIB, "citation", [])
add("C46", "sigma = abcx has order 6 and <sigma^3> is the centre", "PROOF_STEP", "4.1 Degree 6 setup", [608, 614], None,
    kq(614, "we can check that $\\sigma$ is of order $6$ and $\\langle \\sigma^3 \\rangle$ is the center"),
    "In each group (i)-(iv) of Lemma 4.1.1 (with sigma := abcx in (iii),(iv)), sigma has order 6 and <sigma^3> is the centre.",
    [], [], ["C45"], [], "Direct check.", "YES", "Finite group computation; checked by python on the given presentations. A Lean statement of case (i) alone was judged unfaithful (scope: all four groups); a faithful four-group statement needs two semidirect products and was not attempted.",
    "python", ["presentation relations ax=xc etc. define the intended action?", "centre of D_12 is <sigma^3>"])
add("C47", "(4.1) labelling and Lemma 4.1.3", "LEMMA", "4.1 Degree 6 setup", [616, 641], [643, 652],
    kq(617, "\\mathfrak{P}_2 := \\sigma(\\mathfrak{P}_1)"),
    "With P2 := sigma(P1), P3 := sigma^2(P1), P2bar := sigma^4(P1), P3bar := sigma^5(P1) (4.1), sigma|_k acts on Gal(k~/k) with sigma|_k(D_1)=D_2, (sigma|_k)^2(D_1)=D_3, and the cube/fourth/fifth powers giving the conjugate decomposition groups.",
    S24, [], ["C17"], [], "Transport of decomposition groups.", "NO", NOMATHLIB, "informal",
    ["labelling of (4.1) vs Lemma 4.1.3 proof (l. 645) and Lemma 4.1.4 (l. 669-670)"])
add("C48", "Lemma 4.1.2", "LEMMA", "4.1 Degree 6 setup", [629, 629], [631, 631],
    kq(629, "are distinct."), "The six primes of k above p are distinct.", [], [], ["C45"], [],
    "If two coincide, some sigma^j lies in Gal(F/k).", "NO", NOMATHLIB, "informal",
    ["order-3 element argument for non-cyclic Delta"])
add("C49", "Lemma 4.1.4", "LEMMA", "4.1 Degree 6 setup", [656, 665], [667, 680],
    kq(656, "Then there are some x, y, z ∈ X(k_cyc) and a, b, c ∈ ℤ_p such that"),
    "Gal(k~/k)=<gamma,x,y,z>, X(k_cyc)=<x,y,z>, D_1=<gamma>x<x>, D1bar=<gamma x^{a-b-c}y^{a+b-c}z^{a+b+c}>x<x^{-1}>, D_2=<gamma x^{-b-c}y^{a-c}z^{a+b}>x<y^{-1}>, D2bar=<gamma x^a y^b z^c>x<y>, D_3=<gamma x^{a-c}y^{a+b}z^{b+c}>x<z>, D3bar=<gamma x^{-b}y^{-c}z^a>x<z^{-1}>.",
    S24, [], ["C47", "C50", "C22"], [], "As Lemma 3.1.3.", "NO", NOMATHLIB, "informal", [])
add("C50", "Lemma 4.1.4 orbit computation", "DERIVATION", "4.1 Degree 6 setup", [660, 663], [667, 678],
    kq(661, "D̃₁ = ⟨γx^{a-b-c}y^{a+b-c}z^{a+b+c}⟩ × ⟨x^{-1}⟩"),
    "Let s be the Z_p-linear endomorphism of Z_p^4 (basis gamma,x,y,z) with s(x)=y, s(y)=z, s(z)=x^{-1}, s(gamma)=gamma x^a y^b z^c. Then s^2(gamma)=gamma x^{a-c}y^{a+b}z^{b+c}, s^3(gamma)=gamma x^{a-b-c}y^{a+b-c}z^{a+b+c}, s^4(gamma)=gamma x^{-b-c}y^{a-c}z^{a+b}, s^5(gamma)=gamma x^{-b}y^{-c}z^a.",
    [GRP4, "(sigma|_k)^3 acts on X(k_cyc) as -1 (l. 667)"], [], [], [], "Iterate.", "YES", "", "lean", ["exponent bookkeeping"])
add("C51", "Corollary 4.1.5", "COROLLARY", "4.1 Degree 6 setup", [682, 684], None,
    kq(684, "if and only if the condition $a + b \\not\\equiv 0 \\pmod{p}$ holds"),
    "<D_1, D_2> = <gamma,x,y,z^{a+b}>; hence no non-trivial p-extension completely decomposed at p1,p2 and unramified outside {p3, p1bar, p2bar, p3bar} iff a+b != 0 mod p.",
    S24, [], ["C49", "C47"], [], "Join of decomposition groups.", "PARTIALLY",
    "Subgroup join is linear algebra (python); depends on which primes are labelled p_2 vs p_2bar.", "python",
    ["with the labelling (4.1) the join would be <gamma,x,y,z^c>"])
add("C52", "Corollary 4.1.6 determinant identity", "EQUATION", "4.1 Degree 6 setup", [689, 689], [741, 745],
    kq(689, "$$|A| := (a - b + c)\\left((a^2 + bc) + (b^2 - ac) + (c^2 + ab)\\right).$$"),
    "det [[a,b,c],[-c,a,b],[-b,-c,a]] = (a-b+c)((a^2+bc)+(b^2-ac)+(c^2+ab)) for all a,b,c in a commutative ring.",
    [], [], [], [], "Expand.", "YES", "", "lean", ["sign pattern"])
add("C53", "Corollary 4.1.6 rank characterisation of A' (as printed)", "PROOF_STEP", "4.1 Degree 6 setup", [731, 739], [716, 731],
    kq(735, "A(k) = 0 & \\Longleftrightarrow \\text{rank } \\overline{A'} = 3"),
    "A(k) is the cokernel of the 4x4 matrix A' = [[1,0,0,0],[0,a,b,c],[0,-c,a,b],[0,-b,-c,a]] over Z_p; the paper asserts A(k)=0 iff rank(A' mod p) = 3, cyclic iff rank 2, dim 2 iff rank 1.",
    S24, [], ["C49"], [], "Rank of cokernel presentation.", "PARTIALLY",
    "Lean statement rejected twice by the statement auditor (v1: only first line; v2: standing premise dim A(k)/p <= 2 dropped). Retargeted to informal; the adversary's python check covers it.", "informal", ["4x4 vs 3x3 rank count"])
add("C54", "Corollary 4.1.6 (i)-(iii)", "COROLLARY", "4.1 Degree 6 setup", [688, 713], [716, 745],
    kq(692, "(i) $A(k) = 0 \\Leftrightarrow |A| \\not\\equiv 0$."),
    "Mod p: A(k)=0 iff |A| != 0; A(k) cyclic iff |A| = 0 and one of a^2+bc, b^2-ac, c^2+ab != 0; dim A(k)/p = 2 iff all three = 0 and one of a,b,c != 0.",
    S24, [], ["C52", "C53", "C49"], [], "Rank via determinant and 2x2 minors of the 3x3 block.", "PARTIALLY",
    "finite linear algebra mod p; identification with A(k) is number theory", "python",
    ["completeness of the 2x2 minors list", "dim 3 case excluded by Prop 2.4.1(ii)"])
add("C55", "Lemma 4.1.7", "LEMMA", "4.1 Degree 6 setup", [747, 747], [749, 759],
    kq(747, "\\((a^2 + bc) + (c^2 + ab) \\neq 0\\) and \\((b^2 - ac) + (c^2 + ab) \\neq 0\\)"),
    "(a^2+bc)+(c^2+ab) != 0 and (b^2-ac)+(c^2+ab) != 0 in Z_p.", S24, [], ["C49", "C56"], ["[7, Lemmas 2(2), 3]"],
    "Finite index of subgroup generated by inertia/decomposition groups.", "NO", NOMATHLIB, "informal", [])
add("C56", "Lemma 4.1.7 determinant identities", "EQUATION", "4.1 Degree 6 setup", [751, 759], [749, 759],
    kq(756, "= (a^2 + bc) + (c^2 + ab) \\neq 0."),
    "det [[a,c],[-b-c,a+b]] = (a^2+bc)+(c^2+ab) and det [[b,c],[a-c,a+b]] = (b^2-ac)+(c^2+ab).",
    [], [], [], [], "Expand.", "YES", "", "lean", [])
add("C57", "Lemma 4.1.8 |K| identity", "EQUATION", "4.1 Degree 6 setup", [766, 766], None,
    kq(766, "|K| := (a+b+c)^3 + (a+b-c)^3 = 2(a+b) \\left( (a+b)^2 + 3c^2 \\right)."),
    "(a+b+c)^3 + (a+b-c)^3 = 2(a+b)((a+b)^2 + 3c^2).", [], [], [], [], "Expand.", "YES", "", "lean", [])
add("C58", "Lemma 4.1.8", "LEMMA", "4.1 Degree 6 setup", [763, 769], [771, 841],
    kq(769, "Then \\(\\mathcal{K}(G) = 0\\) if and only if \\(|K| \\not\\equiv 0 \\pmod{p}\\)."),
    "K(G)=0 iff |K| != 0 mod p (degree 6).", S24, [], ["C13", "C49", "C57", "C59", "C60"], [],
    "Presentation matrix K' of K(G) and its determinant.", "NO", NOMATHLIB, "informal",
    ["proof concludes '≡ 0' at l. 838, opposite to the statement"])
add("C59", "Lemma 4.1.8: -det of the 3x3 block", "EQUATION", "4.1 Degree 6 setup", [832, 838], [807, 838],
    kq(838, "= (a+b+c)^3 + (a+b-c)^3"),
    "-det [[a+b-c,0,-a-b-c],[a+b+c,a+b-c,0],[0,a+b+c,-a-b+c]] = (a+b+c)^3 + (a+b-c)^3.",
    [], [], [], [], "Expand.", "YES", "", "lean", [])
add("C60", "Lemma 4.1.8: commutator expansions and matrix K'", "DERIVATION", "4.1 Degree 6 setup", [780, 830], [771, 830],
    kq(807, "we obtain a presentation of $K(G)$ whose presentation matrix is given by"),
    "Modulo [R,F] the six images are as in l. 792-805, giving the rows of K' (l. 812-817), which is row-equivalent to the reduced matrix (l. 821-826).",
    [], [], ["C49"], [], "Bilinear alternating expansion of commutators.", "PARTIALLY",
    "Modelled in Lambda^2 of Z_p^4 (alternating bilinear).", "python", ["row 2 of K' vs l. 801"])
add("C61", "Remark 4.1.9 (correspondence with [26])", "PROOF_STEP", "4.1 Degree 6 setup", [843, 856], None,
    kq(853, "\\alpha = j_1 - j_2 \\text{ and } \\alpha \\equiv 0 \\bmod 3 & 2(a + b)"),
    "Under the dictionary j1 = a+b+c, j2 = -a-b+c, alpha = j1 - j2 = 2(a+b).", [], [], [], ["[26]"],
    "Substitution.", "PARTIALLY", "only the alpha = 2(a+b) line is checkable", "informal", [])

# ---------------------------------------------------------------- §4.2
add("C62", "Proposition 4.2.1", "PROPOSITION", "4.2 dim<=1, a+b != 0", [866, 866], [868, 1093],
    kq(866, "then \\( X(\\tilde{k}) \\) is trivial."),
    "Degree 6 with (I)-(III): if dim A(k)/p <= 1 and a+b != 0 mod p then X(k~)=0.", S24, [],
    ["C64", "C68", "C71", "C72", "C75", "C77"], ["[18]", "[12]", "[7]"], "Successive triviality X(k^(2)), X(k^(3)), X(k~).",
    "NO", NOMATHLIB, "informal", [])
add("C63", "Order of A(k) is p^{e+f}", "PROOF_STEP", "4.2 dim<=1, a+b != 0", [868, 873], None,
    kq(873, "Then the order of \\( A(k) \\) is \\( p^{e+f} \\) by the proof of Lemma 4.1.6."),
    "|A(k)| = p^{ord_p(det A)} = p^{e+f}.", S24, [], ["C52", "C54"], [], "Cokernel order = |det|_p^{-1}.",
    "NO", NOMATHLIB, "informal", ["'Lemma 4.1.6' is Corollary 4.1.6"])
add("C64", "Lemma 4.2.2", "LEMMA", "4.2 dim<=1, a+b != 0", [875, 879], [881, 888],
    kq(877, "(i) If \\( e \\neq 0 \\) then \\( X(\\tilde{k}) \\) is trivial."),
    "(i) If a-b+c = 0 mod p then X(k~)=0; (ii) if a-b+c != 0 and both (a^2+bc)+(c^2+ab), (b^2-ac)+(c^2+ab) = 0 mod p then X(k~)=0 (both via |K| != 0 mod p).",
    S24 + ["dim A(k)/p <= 1, a+b != 0 mod p"], [], ["C58", "C65", "C66", "C67", "C54"], [], "Show |K| != 0 mod p.",
    "NO", NOMATHLIB, "informal", [])
add("C65", "Lemma 4.2.2(i) congruence (as printed)", "DERIVATION", "4.2 dim<=1, a+b != 0", [881, 881], [881, 883],
    kq(881, "we obtain \\( |K| \\equiv 8(a + b)(a - ab + b^2) \\)"),
    "For a,b,c in Z/p with c = b-a: |K| = 2(a+b)((a+b)^2+3c^2) equals 8(a+b)(a - ab + b^2), and each of a^2+bc, b^2-ac, c^2+ab equals a - ab + b^2 (as printed, with 'a' not 'a^2').",
    ["p odd prime"], [], ["C57"], [], "Substitute c = b - a.", "YES", "", "lean", ["'a' vs 'a^2' typo"])
add("C66", "Lemma 4.2.2(i) congruence (intended reading a^2)", "DERIVATION", "4.2 dim<=1, a+b != 0", [881, 883], [881, 883],
    kq(883, "Hence \\( a - ab + b^2 \\not\\equiv 0 \\) by Lemma 4.1.6, so \\( |K| \\not\\equiv 0 \\)."),
    "For p odd prime and a,b,c in Z/p with a-b+c = 0: |K| = 8(a+b)(a^2-ab+b^2) and a^2+bc = b^2-ac = c^2+ab = a^2-ab+b^2; hence if a+b != 0 and not all three minors vanish (or not a=b=c=0), |K| != 0.",
    ["p odd prime"], [], ["C57", "C54"], [], "Substitute.", "YES", "Reads the printed 'a - ab + b^2' as a^2 - ab + b^2.", "lean", [])
add("C67", "Lemma 4.2.2(ii) congruence", "DERIVATION", "4.2 dim<=1, a+b != 0", [884, 888], [884, 888],
    kq(887, "we obtain \\( |K| \\equiv 2(a+b) c(a-b+c) \\)"),
    "For a,b,c in Z/p with (a^2+bc)+(c^2+ab) = 0 and (b^2-ac)+(c^2+ab) = 0: |K| = 2(a+b)c(a-b+c); and if c = 0, |K| = 2(a+b)^3.",
    ["p odd prime"], [], ["C57"], [], "Substitute a^2, b^2.", "YES", "", "lean", ["typo 'c ≡ 0' for 'c ≢ 0' at l. 888"])
add("C68", "Lemma 4.2.3 (i)-(ii)", "LEMMA", "4.2.1 X(k^(2)) trivial", [918, 921], [924, 948],
    kq(920, "(i) \\( k^{(1)} \\subset L_0 \\) and \\( [L_0 : k^{(1)}] = p^f \\)."),
    "(i) <I1,I2,I3> subset <gamma, xy, xz^{-1}> with index p^f; (ii) p_i totally inert and p_i-bar totally ramified in k^(1)/k.",
    S24 + ["(4.2): a-b+c unit"], [], ["C49", "C69"], [], "Explicit factorisations.", "PARTIALLY",
    "Index/ramification are lattice computations (C69, python).", "python", [])
add("C69", "Lemma 4.2.3(i) identities", "EQUATION", "4.2.1 X(k^(2)) trivial", [926, 937], [924, 941],
    kq(926, "x^{-b-c}y^{a-c}z^{a+b} = (xy)^{a-c}(xz^{-1})^{-a-b}"),
    "In Z_p^3 (basis x,y,z): (-b-c, a-c, a+b) = (a-c)(1,1,0) - (a+b)(1,0,-1); (a-c, a+b, b+c) = (a+b)(1,1,0) - (b+c)(1,0,-1); and (a+b)(a-c,a+b,b+c) = ((a^2+bc)+(b^2-ac)+(c^2+ab))(1,1,0) + (b+c)(-b-c,a-c,a+b).",
    [GRP4], [], [], [], "Expand.", "YES", "", "lean", [])
add("C70", "Lemma 4.2.3 (iii)", "LEMMA", "4.2.1 X(k^(2)) trivial", [922, 922], [950, 954],
    kq(922, "(iii) \\( L_0 = L(k^{(1)}) \\cap k^{(2)} \\)."), "L_0 = L(k^(1)) cap k^(2), and L_0 is the maximal abelian-over-k subextension of L(k^(1)).",
    S24, [], ["C68"], [], "Galois correspondence / ramification.", "NO", NOMATHLIB, "informal", [])
add("C71", "Lemma 4.2.5", "LEMMA", "4.2.1 X(k^(2)) trivial", [960, 960], [962, 997],
    kq(960, "$L_0 = L(k^{(1)})$, i.e., $L(k^{(1)})$ is abelian over $k$."), "L_0 = L(k^(1)).", S24, [],
    ["C70", "C09", "C06"], [], "Coinvariant/central-class-field argument; M_1 = M_1-bar; k^(1) cap k^(1)-bar = k.",
    "NO", NOMATHLIB, "informal", ["Remark 4.2.4 (l. 956)", "k^(1) cap conj = k uses a-b+c unit"])
add("C72", "Corollary 4.2.6", "COROLLARY", "4.2.1 X(k^(2)) trivial", [999, 1000], [1002, 1006],
    kq(1000, "The module \\( X(k^{(2)}) \\) is trivial."), "X(k^(2)) = 0.", S24, [], ["C70", "C71"], [],
    "Coinvariants via L_1.", "NO", NOMATHLIB, "informal", [])
add("C73", "§4.2.2 N^(1): N^(1) cap N^(1)-bar = k", "PROOF_STEP", "4.2.2 X(k^(3)) trivial", [1010, 1026], None,
    kq(1017, "= \\langle \\gamma, x, y, z \\rangle \\)"),
    "With the definitions of N^(1), N^(1)-bar (both cases), the joins of the corresponding subgroups are all of <gamma,x,y,z>.",
    S24 + ["(4.2)"], [], ["C49"], [], "Lattice computation.", "PARTIALLY", "lattice computation", "python", [])
add("C74", "Lemma 4.2.7", "LEMMA", "4.2.2 X(k^(3)) trivial", [1035, 1035], [1033, 1033],
    kq(1035, "\\( L_2 / N^{(1)} \\) is abelian."), "L_2/N^(1) is abelian (proof omitted).", S24, [], ["C72", "C39"],
    [], "As Lemma 3.1.11.", "NO", NOMATHLIB, "informal", ["'Lemma 4.2.6' is Corollary 4.2.6"])
add("C75", "Lemma 4.2.8", "LEMMA", "4.2.2 X(k^(3)) trivial", [1039, 1039], [1041, 1059],
    kq(1039, "The module \\( X(k^{(3)}) \\) is trivial."), "X(k^(3)) = 0.", S24, [], ["C74", "C73", "C09"], [],
    "As Lemma 4.2.5.", "NO", NOMATHLIB, "informal", ["definition of L_2-bar (l. 1041) repeats L_2"])
add("C76", "Lemma 4.2.9", "LEMMA", "4.2.3 X(k~) trivial", [1073, 1073], [1071, 1071],
    kq(1073, "\\(L_3/N^{(2)}\\) and \\(\\overline{L}_3/\\overline{N}^{(2)}\\) are abelian."), "L_3/N^(2) and L_3-bar/N^(2)-bar are abelian (proof omitted).",
    S24, [], ["C75"], [], "As Lemma 3.1.11.", "NO", NOMATHLIB, "informal", [])
add("C77", "§4.2.3 conclusion: X(k~) = 0", "PROOF_STEP", "4.2.3 X(k~) trivial", [1064, 1093], None,
    kq(1093, "This completes the proof of Proposition 4.2.1."),
    "C/N abelian and a projectivity/splitting argument give a non-trivial unramified abelian extension of k_cyc outside k~ unless X(k~)_{Gal(k~/k)} = 0.",
    S24, [], ["C76", "C06"], [], "Splitting of Gal(C/N).", "NO", NOMATHLIB, "informal",
    ["Gal(C/N) direct-summand argument", "N <-> <x^{a+b-c}y^{a+b+c}, z> is a Z_p^2-extension?"])

# ---------------------------------------------------------------- §4.3
add("C78", "Proposition 4.3.1", "PROPOSITION", "4.3 dim<=1, a+b = 0", [1097, 1097], [1107, 1171],
    kq(1097, "then \\( X(\\tilde{k}) \\) is not trivial."),
    "Degree 6 with (I)-(III): if dim A(k)/p <= 1 and a+b = 0 mod p then X(k~) != 0.", S24, [],
    ["C80", "C82", "C83", "C84", "C85", "C86", "C87", "C23"], [], "Construct k_inf and an unramified p-split L'/k_inf with J = -1; contradict Cor 2.3.3.",
    "NO", NOMATHLIB, "informal", [])
add("C79", "Remark 4.3.2", "PROOF_STEP", "4.3 dim<=1, a+b = 0", [1099, 1105], None,
    kq(1102, "0 \\equiv |A| \\equiv (c-a)^3 \\equiv c-a."),
    "In Z/3: if a+b = 0 then |A| = a^3-b^3+c^3+3abc = (c-a)^3 = c-a; and c = a forces a^2+bc = b^2-ac = c^2+ab = 0.",
    ["p = 3"], [], ["C52"], [], "Freshman's dream mod 3.", "YES", "", "lean", [])
add("C80", "§4.3: a-c != 0 and b+c != 0 mod p", "DERIVATION", "4.3 dim<=1, a+b = 0", [1107, 1113], None,
    kq(1113, "we have \\( a^2 + bc \\equiv a(a-c),\\; b^2 - ac \\equiv a(a-c),\\; c^2 + ab \\equiv (c+a)(c-a) \\)"),
    "For a,b,c in Z/p with a+b = 0: a^2+bc = a(a-c), b^2-ac = a(a-c), c^2+ab = (c+a)(c-a); hence if one of these is non-zero then a-c != 0 and b+c != 0.",
    ["p odd prime"], [], ["C54"], [], "Substitute b = -a.", "YES", "", "lean", [])
add("C81", "§4.3: P_m^(1) Q_m^(1) is a (p^m,p^m)-extension", "PROOF_STEP", "4.3 dim<=1, a+b = 0", [1115, 1119], None,
    kq(1119, "Therefore \\( P_m^{(1)} Q_m^{(1)}/k \\) is a \\( (p^m, p^m) \\)-extension unramified outside \\( p \\)."),
    "<D1,D2> = <gamma,x,y,z^{a+b}>, <D1,D3> = <gamma,x,y^{a+b},z>, their intersection is <gamma,x,y^{a+b},z^{a+b}> and their join is everything.",
    S24, [], ["C49"], [], "Lattice computation.", "PARTIALLY", "lattice computation", "python", [])
add("C82", "Lemma 4.3.3(i) J identity", "EQUATION", "4.3 dim<=1, a+b = 0", [1130, 1130], [1127, 1133],
    kq(1130, "J(\\gamma) = \\gamma x^{a-b-c} y^{a+b-c} z^{a+b+c} = \\gamma \\cdot x^{a-b-c} \\cdot (y z^{-1})^{a+b-c} \\cdot z^{2(a+b)}"),
    "In Z_p^4 (basis gamma,x,y,z): (1, a-b-c, a+b-c, a+b+c) = (1,0,0,0) + (a-b-c)(0,1,0,0) + (a+b-c)(0,0,1,-1) + 2(a+b)(0,0,0,1).",
    [GRP4], [], ["C50"], [], "Expand.", "YES", "", "lean", [])
add("C83", "Lemma 4.3.3", "LEMMA", "4.3 dim<=1, a+b = 0", [1121, 1125], [1127, 1135],
    kq(1123, "(i) \\( R_m^{(1)}/k \\) is a cyclic \\( p \\)-extension of degree \\( p^m \\)"),
    "R_m^(1) <-> <gamma,x,yz^{-1},z^{a+b}>: cyclic of degree p^m with J = -1; p2,p2bar,p3,p3bar totally ramified and p1,p1bar split completely.",
    S24 + ["a+b = 0 mod p, m = ord_p(a+b)"], [], ["C82", "C80", "C49"], [], "Lattice computations.", "PARTIALLY",
    "lattice computation", "python", [])
add("C84", "R_m^(2), R_m^(3) and their splitting", "PROOF_STEP", "4.3 dim<=1, a+b = 0", [1137, 1151], None,
    kq(1139, "R_m^{(2)} \\leftrightarrow \\langle \\gamma x^{a-c}, y, xz, x^{a+b} \\rangle"),
    "R_m^(2) <-> <gamma x^{a-c}, y, xz, x^{a+b}> and R_m^(3) <-> <gamma x^{a-c}, xy^{-1}, z, y^{a+b}> are cyclic of degree p^m with the stated ramification/splitting.",
    S24, [], ["C49", "C80"], [], "Lattice computations.", "PARTIALLY", "lattice computation", "python", [])
add("C85", "L'_m = R^(2) R^(3) and J = -1 on Gal(L'_m/k)", "PROOF_STEP", "4.3 dim<=1, a+b = 0", [1153, 1159], None,
    kq(1155, "L'_m := R^{(2)}_m R^{(3)}_m \\leftrightarrow \\langle \\gamma x^{a-c}, xy^{-1}z, x^{a+b}, y^{a+b}, z^{a+b} \\rangle"),
    "The intersection of the R^(2), R^(3) subgroups is <gamma x^{a-c}, xy^{-1}z, x^{a+b}, y^{a+b}, z^{a+b}>, it lies in the R^(1) subgroup, and J acts as -1 on the quotient.",
    S24, [], ["C84", "C83"], [], "Lattice computations.", "PARTIALLY", "lattice computation", "python", [])
add("C86", "k_m cyclic of degree p^m, p totally ramified", "PROOF_STEP", "4.3 dim<=1, a+b = 0", [1161, 1165], None,
    kq(1165, "Then we see that \\( k_m/k \\) is a cyclic extension of degree \\( p^m \\) and that \\( p \\) is totally ramified in \\( k_m/k \\)."),
    "k_m <-> <gamma x^{a-c}, xy^{-1}z, xy, x^{a+b}, y^{a+b}, z^{a+b}> is cyclic of degree p^m and all six inertia groups surject.",
    S24, [], ["C85"], [], "Lattice computations.", "PARTIALLY", "lattice computation", "python", [])
add("C87", "(4.5): <gamma x^{a-c}, xy^{-1}z, xy> = <J(gamma) gamma, xy^{-1}z, xy>", "EQUATION", "4.3 dim<=1, a+b = 0",
    [1167, 1169], None, kq(1168, "k_\\infty \\leftrightarrow \\langle \\gamma x^{a-c}, xy^{-1}z, xy \\rangle = \\langle J(\\gamma)\\gamma, xy^{-1}z, xy \\rangle."),
    "For p odd prime and a,b,c in Z_p (with a+b = 0 mod p, a+b != 0, a-c and b+c units): the Z_p-submodules of Z_p^4 spanned by {gamma x^{a-c}, xy^{-1}z, xy} and by {J(gamma)gamma, xy^{-1}z, xy} coincide, where J(gamma)gamma = gamma^2 x^{a-b-c} y^{a+b-c} z^{a+b+c}.",
    [GRP4, "a+b = 0 mod p, m = ord_p(a+b) finite (l. 1107)"], [], ["C50"], [], "Asserted.", "YES", "", "lean",
    ["equality may hold only modulo (a+b)-th powers"])
add("C88", "k_inf/k: J = -1, p totally ramified, contradiction (end of Prop 4.3.1)", "PROOF_STEP", "4.3 dim<=1, a+b = 0",
    [1171, 1171], None, kq(1171, "Then \\( J \\) acts on \\( \\operatorname{Gal}(k_\\infty/k) \\) as \\( -1 \\) and \\( k_m \\subset k_\\infty \\)."),
    "J acts on Gal(k_inf/k) as -1, k_m subset k_inf, p totally ramified in k_inf/k; X'(k_inf) ->> Gal(L'/k_inf) with J = -1 contradicts Cor 2.3.3.",
    S24, [], ["C87", "C86", "C23"], [], "Combine.", "NO", NOMATHLIB, "informal", ["validity of (4.5)"])

# ---------------------------------------------------------------- §4.4
add("C89", "Proposition 4.4.1", "PROPOSITION", "4.4 dim = 2", [1179, 1179], [1181, 1452],
    kq(1179, "If \\( \\dim_{\\mathbb{F}_p} A(k)/pA(k) = 2 \\) then \\( X(\\tilde{k}) \\) is not trivial."),
    "Degree 6 with (I)-(III): if dim A(k)/p = 2 then X(k~) != 0.", S24, [], ["C90", "C91", "C92", "C93", "C94", "C95", "C96", "C23"], [],
    "Construct k_inf inside P_inf Q_inf; J = -1; contradiction with Cor 2.3.3.", "NO", NOMATHLIB, "informal", [])
add("C90", "Lemma 4.4.2", "LEMMA", "4.4 dim = 2", [1187, 1189], [1191, 1203],
    kq(1189, "(ii) \\( a + b + c \\not\\equiv 0, \\quad a + b - c \\not\\equiv 0 \\)."),
    "For p odd prime, a,b,c in Z/p not all 0 with a^2+bc = b^2-ac = c^2+ab = 0: (i) a,b,c all non-zero; (ii) a+b+c != 0 and a+b-c != 0.",
    ["p odd prime"], [], ["C54"], [], "Case analysis.", "YES", "", "lean", ["2a(a+b) step", "p=3 special cases"])
add("C91", "Lemma 4.4.3 (i)", "LEMMA", "4.4 dim = 2", [1214, 1216], [1219, 1262],
    kq(1216, "(i) \\( Z = \\langle \\gamma^{a+b+c} x^{a(a+b+c)} y^{c(a+b-c)} z^{c(a+b+c)}, x^{(a+b+c)^2} y^{-(a+b-c)^2} z^{-(a+b-c)(a+b+c)} \\rangle. \\)"),
    "Z := <D1,D1bar> cap <D2,D2bar> equals the span Z' of the two displayed elements (memberships l. 1232-1244 and saturation l. 1250-1262).",
    S24, [], ["C49", "C90"], [], "Membership + saturation + rank count.", "PARTIALLY", "lattice computation over Z_p", "python",
    ["exponents in the displayed decompositions (l. 1233, 1235)"])
add("C92", "Lemma 4.4.3 (ii): J(gamma)gamma in Z", "EQUATION", "4.4 dim = 2", [1217, 1217], [1264, 1297],
    kq(1217, "(ii) The complex conjugation \\( J \\in \\operatorname{Gal}(k/k^+) \\) acts on \\( \\langle \\gamma, x, y, z\\rangle / Z \\) as \\(-1\\)."),
    "In Z^4 (basis gamma,x,y,z), with g1 = (a+b+c, a(a+b+c), c(a+b-c), c(a+b+c)), g2 = (0,(a+b+c)^2, -(a+b-c)^2, -(a+b-c)(a+b+c)), w = (2, a-b-c, a+b-c, a+b+c): (a+b+c) w = 2 g1 - g2 (so w is in Z when a+b+c is a unit).",
    [GRP4], [], ["C91"], [], "Row reduction.", "YES", "", "lean", [])
add("C93", "⟨D1, D1bar, I3⟩ has finite index; <Z,x> = <D1,D1bar>, <Z,y> = <D2,D2bar>", "PROOF_STEP", "4.4 dim = 2",
    [1299, 1303], None, kq(1303, "On the other hand, we can easily check $\\langle Z, x \\rangle = \\langle D_1, D_{\\overline{1}} \\rangle$"),
    "<D1,D1bar,I3> = <gamma,x,y^{-c}z^a,y^{a+b}z^{b+c}> has finite index iff (a^2+bc)+(c^2+ab) != 0; <Z,x> = <D1,D1bar>; <Z,y> = <D2,D2bar>.",
    S24, [], ["C91", "C55"], [], "Lattice computation.", "PARTIALLY", "lattice computation", "python", [])
add("C94", "Lemma 4.4.4 (i)-(ii): k_inf and unramifiedness of p3 in P_inf Q_inf/k_inf", "LEMMA", "4.4 dim = 2",
    [1305, 1336], [1339, 1360], kq(1307, "then $d$ is an integer satisfying $\\pm 1 + pd \\neq \\beta/\\alpha$"),
    "With <Z,I3> = <Z, x^alpha y^beta> and d chosen as stated, k_inf <-> <Z, x y^{±1+pd}> is a Z_p-extension, P_inf Q_inf/k_inf is a Z_p-extension and p3, p3bar are unramified in it; J acts as -1 on Gal(k_inf/k).",
    S24, [], ["C91", "C92", "C93"], [], "Rank argument.", "NO",
    "Statement text of Lemma 4.4.4 is garbled/missing in the manuscript (l. 1305-1336).", "informal",
    ["definition of d does not obviously guarantee the rank-4 claim (l. 1345-1358)"])
add("C95", "Lemma 4.4.4 (iii): non-split computations", "PROOF_STEP", "4.4 dim = 2", [1362, 1442], None,
    kq(1442, "This matrix has rank 4 since \\( 4(a + b)c \\in \\mathbb{Z}_p^\\times \\)."),
    "The displayed 5x4 matrices mod p have rank 4 in both cases a+b = 0 and a+b != 0 mod p (row operations as printed).",
    S24, [], ["C90", "C91"], [], "Row reduction mod p.", "PARTIALLY", "matrix computations", "python",
    ["row operation results l. 1433-1434"])
add("C96", "Lemma 4.4.4 (iii): p ramified in k_inf/k", "PROOF_STEP", "4.4 dim = 2", [1444, 1444], None,
    kq(1444, "Next, we show that \\(p\\) is unramified in \\(k_\\infty/k\\)."),
    "Every prime above p ramifies in k_inf/k (the text announces 'unramified' and concludes 'ramified').",
    S24, [], ["C94", "C28"], ["[7, Lemma 3]"], "P_inf Q_inf/k_inf unramified forces ramification in k_inf/k.", "NO", NOMATHLIB,
    "informal", ["'unramified' vs 'ramified'"])
add("C97", "End of proof of Proposition 4.4.1", "PROOF_STEP", "4.4 dim = 2", [1446, 1452], None,
    kq(1452, "So, \\(X(\\widetilde{k})\\) is not trivial."),
    "p3 splits in P_inf Q_inf/k_inf, giving an unramified p-split L'/k_inf with J = -1; contradiction with Cor 2.3.3.",
    S24, [], ["C94", "C95", "C96", "C23"], [], "Combine.", "NO", NOMATHLIB, "informal", [])

claims = {"claims": C, "coverage_notes": [
    "Lemma 3.1.9 'truncated_suspect': lines 492-500 are embedded base64 figure images (Figures 1-3) between the statement (l. 489) and the proof (l. 503); the statement is the single line 489.",
    "Proof 'partial' items: the regex proof-end detector runs to the next heading. Each proof's own last line is covered: Lemma 2.1.5 ends l. 88; Cor 2.3.2 ends l. 200; Cor 2.3.3 ends l. 221; Prop 2.4.1 ends l. 238 (l. 240-246 are C19/C20); Lemma 3.1.2 ends l. 283; Cor 3.1.5 ends l. 368 (l. 370-374 is OCR prose); Lemma 3.1.6 ends l. 406 (l. 410-421 is C33); Lemma 4.1.3 ends l. 652; Lemma 4.1.7 ends l. 759; Lemma 4.1.8 ends l. 841 (Remark 4.1.9 is C61); Lemma 4.3.3 ends l. 1135 (rest of §4.3 is C84-C88); the proof at l. 1339 is Lemma 4.4.4 (C94-C96) followed by C97 and the closing Question (l. 1454-1456, not a claim)."
  ]}
(AD / "audit").mkdir(exist_ok=True)
(AD / "audit" / "claims.json").write_text(json.dumps(claims, indent=2, ensure_ascii=False), encoding="utf-8")
print(len(C), "claims written")
