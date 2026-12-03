"""Builds audit/claims.json (raw strings keep LaTeX quotes exact)."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
C = []


def c(cid, label, typ, loc, sl, pl, kq, rest, assm, defs, dep, cites, strat, form, note, tgt, ep):
    C.append(dict(claim_id=cid, label=label, type=typ, location=loc, statement_lines=sl,
                  proof_lines=pl, key_quote=kq, restatement=rest, assumptions=assm,
                  definitions=defs, depends_on=dep, cited_results=cites, proof_strategy=strat,
                  formalizable=form, formalizability_note=note, verification_target=tgt,
                  error_potential=ep))


NOMOT = "Chow motives, correspondences and Chow groups are not in Mathlib."

c("C01", "Multiplicativity <=> small-diagonal decomposition", "EQUATION", "Intro (multiplicative decomposition)",
  [7, 13], None, r"vanishes unless $i + j = k$",
  "For X smooth proper of dim d with Chow–Künneth decomposition h(X)=⊕h^i(X), the product h^i⊗h^j→h^k vanishes unless i+j=k iff [Δ_(3)] = Σ_{i+j+k=2d}(π_i×π_j×π_k)_*[Δ_(3)] in CH_d(X^3).",
  ["X smooth proper, dim d", "Chow–Künneth decomposition exists"], ["π_i projectors l.12"], [], ["[SV16]"],
  "Unwinding the product as the correspondence Δ_(3), with transposes π_k^t = π_{2d-k}.",
  "NO", NOMOT, "informal", ["index convention i+j+k=2d vs i+j=k (transpose)"])

c("C02", "Eq. (1): curve case of multiplicativity", "EQUATION", "Intro (curves)",
  [17, 28], [31, 31], r"depending on the choice of a degree 1 zero-cycle",
  "For a curve X with degree-1 zero-cycle o_X and projectors π_0=[X]×o_X, π_2=o_X×[X], π_1=Δ−π_0−π_2, multiplicativity is equivalent to [Δ_(3)] = Δ_(2)×o_X + perm − [X]×o_X×o_X − perm.",
  ["X smooth projective curve", "deg o_X = 1"], ["π_0, π_1, π_2 l.28"], ["C01"], [],
  "Specialise C01 to d=1 and evaluate the components (C03).",
  "NO", NOMOT, "informal", ["projector convention [X]×o vs o×[X]", "signs / permutation count"])

c("C03", "Component identities for the curve case", "DERIVATION", "Intro (curves)",
  [31, 31], None, r"[X] \times o_X \times o_X = (\pi_0 \times \pi_2 \times \pi_2)_*[\Delta_{(3)}]",
  "Δ_(2)×o_X = Σ_{i+j=2}(π_i×π_j×π_2)_*[Δ_(3)] and [X]×o_X×o_X = (π_0×π_2×π_2)_*[Δ_(3)].",
  ["conventions of l.28"], [], ["C02"], [], "Direct computation of push-forwards of the small diagonal.",
  "NO", NOMOT, "informal", ["correspondence direction convention"])

c("C04", "Gross–Schoen vanishing only for canonical o_X; equivalence with Ceresa", "APPLICATION", "Intro (curves)",
  [31, 31], None, r"can only vanish when $o_X = \frac{1}{2g-2} K_X$",
  "Condition (1) is the vanishing of the Gross–Schoen cycle of o_X; it can vanish only if o_X = K_X/(2g−2), and then it is equivalent to vanishing of the Ceresa cycle.",
  ["implicit: g ≥ 2"], [], ["C02"], ["[GS95]", "[FLV21b, §3]", "[Cer83]"], "Citation.",
  "NO", NOMOT, "citation", ["undefined for g = 1 (2g−2 = 0)"])

c("C05", "H^4(F(Σ,3)) decomposition", "EQUATION", "Intro example",
  [33, 35], None, r"H⁴(F(Σ, 3), ℚ) ≅ V₂ ⊗ σ₁₁₁ ⊕ V₁ ⊗ σ₃",
  "For Σ a closed surface of genus g (large), H^4(F(Σ,3),Q) ≅ V_2⊗σ_{111} ⊕ V_1⊗σ_3 as Sp_2g × S_3 representation (up to Gr).",
  ["g large"], ["V_λ, σ_μ l.35"], [], [], "Not given (presumably Totaro spectral sequence).",
  "NO", "Configuration space cohomology with Sp-action not in Mathlib.", "informal", ["V_2 ambiguous (Sym^2 vs Λ^2_0)", "missing summands"])

c("C06", "E_2^{3,4} ≅ Q in Leray for M_{g,3}→M_g and must be killed", "DERIVATION", "Intro example",
  [35, 39], None, r"must be killed by a differential",
  "Since H^3(M_g,V_1) ≅ Q for g≫0 [Loo96], E_2^{3,4} ≅ Q in the Leray SS of M_{g,3}→M_g; stable cohomology of M_{g,n} is in even degrees, so this class is killed by a differential.",
  ["g ≫ 0"], [], ["C05"], ["[Loo96]"], "Combine C05 with Looijenga's stable cohomology.",
  "NO", "Moduli stacks of curves not in Mathlib.", "informal", ["H^3(M_g,V_2) contribution", "σ_3 isotypic count"])

c("C07", "1.17 Totaro SS argument reduces H(H_{g,n}) to Sp-modules", "DERIVATION", "1.17",
  [41, 41], None, r"The Totaro spectral sequence [Tot96] can be used to calculate",
  "Mod(Σ)-equivariant Totaro SS induces a filtration with Gr H(F(Σ,n)) an algebraic Sp_2g-rep; by Cor 1.10 and 1.15, computing H(H_{g,n}) reduces to Gr H(F(Σ,n)) as Sp-module and H(H_g,V_λ).",
  [], [], [], ["[Tot96]", "Cor 1.10, Cor 1.15 (not in excerpt)"], "Combination of cited results.",
  "NO", "Relies on Corollaries not stated in the excerpt.", "informal", ["uses statements absent from excerpt"])

c("C08", "1.21 comparison of H_{∞,n} and M_{∞,n}", "APPLICATION", "1.21",
  [43, 43], None, r"in this range they coincide with the tautological rings",
  "Stable cohomology of M_{∞,n} is algebraic/tautological; stable cohomology of H_{∞,n} is not pure; Chow groups of H_{g,n} determined for n ≤ 2g+6 [CL22], coinciding with tautological rings [Tav18].",
  [], [], [], ["[CL22]", "[Tav18]"], "Citation.", "NO", "Literature survey.", "citation", ["range n ≤ 2g+6"])

c("C09", "2.1 Formality: C(X,Q) ≃ H(X,Q) compatibly with MHS", "PROPOSITION", "2.1",
  [47, 49], None, r"implies that \( h(X) \) is isomorphic as a commutative monoid to the direct sum",
  "If X admits a multiplicative decomposition, C•(X,Q) ≃ H•(X,Q) as commutative dg algebras in MHS.",
  ["X smooth proper over C, multiplicative decomposition"], [], ["C01"], ["[Tub23]"],
  "Symmetric monoidal realisation functors applied to h(X) ≅ ⊕h^i(X) as commutative monoids; rectification of E∞ algebras over Q.",
  "NO", "∞-categorical Hodge realisation not in Mathlib.", "informal", ["rectification uniqueness", "monoidality of realisation"])

c("C10", "Proof of Theorem 1.8 (cohomology of F(X,n) is a sum of pure HS)", "PROOF_STEP", "2.2",
  [51, 69], [53, 69], r"Since this category is semisimple, the resulting cochain complex is quasi-isomorphic to its cohomology",
  "With CF(−,n) preserving quasi-isos and computing H_c(F(X,n)), plugging in H(X) with pure HS yields a complex of pure polarizable HS, hence formal; H_c(F(X,n)) and by Poincaré duality H(F(X,n)) are direct sums of pure HS.",
  ["X smooth proper with multiplicative decomposition"], [], ["C09"], ["[Pet20]"],
  "Semisimplicity of polarizable pure HS.", "NO", "Hodge theory not in Mathlib.", "informal",
  ["weights: complex of pure HS of different weights", "Poincaré duality for F(X,n) (smooth, non-compact)"])

c("C11", "2.3 diagrammatic model of CF via partition lattice", "PROOF_STEP", "2.3",
  [71, 71], None, r"The total homotopy fiber\(^3\) of this diagram is quasi-isomorphic to",
  "The Π_n-diagram k-block ↦ C_c(X^k,R) has total homotopy fiber ≃ C_c(F(X,n),R); over Q it is reconstructed from a cdga model; DJ20 gives an étale-motivic model.",
  [], [], [], ["[Pet17]", "[DJ20]", "[Ivo16, Tub23]"], "Citation.",
  "NO", "Homotopy theory of diagrams not in Mathlib.", "informal", ["variance of the diagram (covariant vs contravariant)"])

c("C12", "Proof of Theorem 1.13 (family version)", "PROOF_STEP", "2.3",
  [73, 88], [73, 88], r"Rf!(n)Q is a direct sum of degree-shifted polarizable variations of Hodge structure",
  "For X→S smooth proper with fiberwise multiplicative decomposition, Rf^{(n)}_! Q (and Rf^{(n)}_* Q) is a direct sum of shifted polarizable VHS.",
  ["fiberwise multiplicative decomposition"], [], ["C11"], ["[DJ20]", "[Ayo07a, Ayo07b, Ayo14, CD16]", "[GM03]", "[Tub23]"],
  "Postnikov system of pure objects + semisimplicity of pure MHM of fixed weight.", "NO", "Mixed Hodge modules not in Mathlib.", "informal",
  ["fiberwise vs relative decomposition", "semisimplicity of polarizable pure Hodge modules"])

c("C13", "3.1 Torelli open embedding and Gysin sequence", "APPLICATION", "3.1",
  [103, 121], None, r"The complement A2 \ M2 is the locus A1,1 of products of elliptic curves",
  "Torelli map M_2 → A_2 is an open embedding with complement A_{1,1} ≅ Sym^2 M_{1,1}, giving a Gysin LES … → H^k(A_{1,1},V_λ)(−1) → H^{k+2}(A_2,V_λ) → H^{k+2}(M_2,V_λ) → H^{k+1}(A_{1,1},V_λ)(−1) → …",
  [], [], [], [], "Standard.", "NO", "Moduli of abelian surfaces not in Mathlib.", "informal",
  ["codimension of A_{1,1} is 1 → twist (−1) and degree shift 2? (shift should match codim 1: k → k+2)"])

c("C14", "3.2 H^k(M_2,V_λ) nonzero only for k ∈ {1,2,3}", "PROPOSITION", "3.2",
  [123, 132], None, r"is nontrivial only for k ∈ {1, 2, 3}",
  "For λ ≠ 0, H^k(M_2,V_λ) = 0 unless k ∈ {1,2,3}, since vcd of Mod_2 is 3 and H^0 = 0 because Mod_2 surjects onto Sp_4(Z).",
  ["λ ≠ 0"], [], ["C13"], ["vcd(Mod_g) = 4g−5"], "vcd + invariants.", "NO", "Group cohomology of mapping class groups not in Mathlib.", "informal",
  ["vcd value 4g−5 = 3 for g = 2"])

c("C15", "Cohomology of local systems on A_{1,1} (Künneth / Sym^2 / ∧^2)", "EQUATION", "3.3",
  [134, 151], None, r"decomposes as a direct sum of local systems denoted",
  "H(A_{1,1},U_{a,b}) ≅ H(M_{1,1},V_a)⊗H(M_{1,1},V_b), H(A_{1,1},U_a^+) ≅ Sym^2 H(M_{1,1},V_a), H(A_{1,1},U_a^−) ≅ ∧^2 H(M_{1,1},V_a).",
  [], [], [], ["[Pet13, Prop 3.4]"], "Künneth for Sym^2 M_{1,1} quotient.", "NO", "Local systems on stacks not in Mathlib.", "informal",
  ["graded Sym^2 vs ungraded Sym^2 (Koszul sign)"])

c("C16", "Eichler–Shimura for M_{1,1}", "EQUATION", "3.3",
  [151, 162], None, r"is determined by the Eichler–Shimura isomorphism",
  "H^k(M_{1,1},V_ℓ) = Q if k=ℓ=0; S_{ℓ+2} ⊕ Q(−1−ℓ) if k=1, ℓ>0 even; 0 otherwise.",
  [], [], [], ["[Ver61, Del69, Zuc79]"], "Citation.", "NO", "Modular forms cohomology not in Mathlib.", "citation",
  ["Eisenstein twist Q(−1−ℓ)", "ℓ=0 in degree 1"])

c("C17", "3.4 only U_{a,0}, a>0 even, have nontrivial H^1", "DERIVATION", "3.4",
  [164, 164], None, r"the only local systems on \( A_{1,1} \) with nontrivial \( H^1 \) are the ones of the form \( U_{a,0} \) with \( a > 0 \) even",
  "From C15–C16: H^1(A_{1,1},U) ≠ 0 only for U = U_{a,0} with a>0 even.",
  [], [], ["C15", "C16"], [], "Degree bookkeeping in Künneth.", "PARTIALLY", "Bookkeeping is formalizable only after modelling graded cohomology; done informally.", "informal",
  ["U_a^± with a=0 vs a>0", "ordering a,b of U_{a,b}"])

c("C18", "3.4 branching: one U_{a-b,0}(−b) summand; trivial summand iff a=b even", "APPLICATION", "3.4",
  [164, 164], None, r"namely the local system \( U_{a-b,0}(-b) \)",
  "Restricted to A_{1,1}, V_{a,b} contains exactly one summand U_{a−b,0}(−b) (none if a=b), and contains U_0^+ iff a = b ≡ 0 mod 2.",
  [], [], [], ["[Pet13, Prop 3.4]"], "Citation of branching formula.", "NO", "Branching formula Sp4 → SL2⋊Σ2 not in Mathlib.", "citation",
  ["parity condition a=b even vs a=b"])

c("C19", "Prop 3.5 (H^0 part)", "PROPOSITION", "3.5",
  [166, 174], [164, 164], r"The cohomology \( H^k(A_{1,1}, V_\lambda) \) in degrees \( k = 0 \) and \( k = 1 \) is given by",
  "For λ=(a,b) even: H^0(A_{1,1},V_λ) = Q(−b) if a=b≡0 mod 2, else 0.",
  ["λ even"], [], ["C18", "C16", "C15"], [], "Trivial summand U_0^+(−b).", "NO", "Depends on branching formula.", "informal",
  ["twist (−b)"])

c("C20", "Prop 3.5 (H^1 part)", "PROPOSITION", "3.5",
  [176, 186], [164, 164], r"S_{a-b+2}(-b) \oplus \mathbb{Q}(-1 - a) & a > b",
  "For λ=(a,b) even: H^1(A_{1,1},V_λ) = S_{a−b+2}(−b) ⊕ Q(−1−a) if a>b, 0 if a=b. Formal core: for a>b with a+b even, a−b is even and positive (so C16 applies to U_{a−b,0}) and the Eisenstein twist −1−(a−b) shifted by −b equals −1−a.",
  ["λ even", "a ≥ b"], [], ["C17", "C18", "C16"], [],
  "H^1(U_{a−b,0}(−b)) = (S_{a−b+2} ⊕ Q(−1−(a−b)))(−b).", "PARTIALLY", "Only the parity and twist arithmetic is formalized.", "lean",
  ["twist arithmetic", "parity of a−b"])

c("C21", "3.7 H^2(A_2,V_λ)", "EQUATION", "3.7",
  [190, 198], None, r"we read from [Pet15] that if",
  "For λ=(a,b) even, H^2(A_2,V_λ) = Q(−1−b)^{⊕ s_{a+b+4}} if a = b ≡ 0 mod 2, else 0.",
  ["λ even"], ["s_k l.200"], [], ["[Pet15, Thm 2.1]"], "Citation.", "NO", "Cohomology of A_2 not in Mathlib.", "citation", ["exponent s_{a+b+4}", "twist"])

c("C22", "3.7 Gysin H^0 → H^2 possibly nonzero iff a=b even and s_{a+b+4}>0; nonzero [Pet16]", "APPLICATION", "3.7",
  [200, 212], None, r"The Gysin map was shown to always be nonzero",
  "Comparing C19 and C21, the Gysin map H^0(A_{1,1})(−1) → H^2(A_2) can be nonzero only if a=b even and s_{a+b+4}>0, and it is then nonzero [Pet16, §5] (stalk argument at the maximally degenerate point).",
  [], [], ["C19", "C21"], ["[Pet16, §5]"], "Satake compactification stalks, Harder's formula.", "NO", "Satake compactification not in Mathlib.", "citation",
  ["left vertical arrow iso since R^0 j'_* Q ≅ Q"])

c("C23", "Theorem 3.8: H^1(M_2,V_λ) = Q(−3) iff λ=(2,2)", "THEOREM", "3.8",
  [212, 219], [200, 212], r"The outcome is the following theorem.",
  "For λ ≠ 0 even, H^1(M_2,V_λ) ≅ Q(−3) if λ=(2,2), else 0. Formal core (derivation): with H^1(A_2,V_λ)=0, H^1(M_2,V_λ) = ker(Gysin on H^0(A_{1,1},V_λ)(−1)), nonzero exactly when a=b even and s_{a+b+4}=0; for (a,b) ≠ (0,0) with b ≤ a and a+b even this happens iff (a,b)=(2,2), and then the twist is −1−b = −3.",
  ["λ even, λ ≠ 0", "implicit: H^1(A_2,V_λ)=0 for λ≠0"], ["s_k"], ["C13", "C19", "C21", "C22"], [],
  "Gysin LES + C22.", "PARTIALLY", "Formalized: the combinatorial reduction to (2,2) with s_k given by the classical dimension formula.", "lean",
  ["needs H^1(A_2,V_λ)=0", "whether λ odd excluded", "twist −3"])

c("C24", "3.9 H^3(A_2,V_{a,b}) relevant summands and Watanabe's injectivity", "APPLICATION", "3.9",
  [221, 237], None, r"Part of this was proven by Watanabe [Wat18]",
  "H^3(A_2,V_{a,b}) contains S_{a−b+2}(−1−b)^{s_{a+b+4}} ⊕ Q(−2−a)^{s_{a+b+4}} (plus Q(−2−a) if b=0), other terms irrelevant; Watanabe: if a>b and s_{a+b+4}>0, the Gysin map is injective on the Eisenstein summand; stalk of R^1 i_*V_a at infinity is 1-dim for even a≥0.",
  [], [], ["C20", "C21"], ["[Pet15]", "[Wat18]"], "Citation + stalk argument.", "NO", "Cohomology of A_2 not in Mathlib.", "citation",
  ["twist bookkeeping: 'H^1(A_{1,1},V_{a,b})(−1) ≅ S_{a−b+2}(−b) ⊕ Q(−1−a)' vs Prop 3.5", "'summand Q(−2−a) of H^1(A_{1,1},V_{a,b})' missing (−1)"])

c("C25", "3.10 Gysin injective on Q(−2−a) when b = 0", "PROPOSITION", "3.10",
  [239, 248], [249, 306], r"We will now improve on this by showing moreover that if \( b = 0 \)",
  "If b=0, the summand Q(−2−a) of H^1(A_{1,1},V_{a,0})(−1) injects into H^3(A_2,V_{a,0}) under the Gysin map.",
  ["a > 0 even"], [], ["C24"], ["[Pet16, §5] Harder's formula", "Kostant", "[Sch95, Table 2.3.4]"],
  "Stalks at the 1-dimensional boundary stratum via Klingen parabolic; Poincaré dual of a restriction map that is an isomorphism.",
  "NO", "Harder's formula / Lie algebra cohomology of Sp4 not in Mathlib.", "informal", ["choice of η and parabolic"])

c("C26", "3.10 Harder's formula collapses to H^3(u,V_{a,0}); Kostant SL2-types", "PROOF_STEP", "3.10",
  [275, 281], None, r"We claim that this expression equals H³(u, Vₐ,₀)",
  "⊕_{p+q=3} H^p(M(Z),H^q(u,V_{a,0})) = H^3(u,V_{a,0}), since by Kostant H^q(u,V_{a,b}) as SL_2-module is Sym^b for q=0,3 and Sym^{a+1} for q=1,2, and odd symmetric powers have no SL_2(Z)-cohomology.",
  ["b = 0", "a even"], [], ["C25"], ["Kostant", "[Sch95, Table 2.3.4]"], "Kostant's theorem over W^P.", "NO", "Kostant's theorem not in Mathlib.", "informal",
  ["Kostant weights", "M(Z) includes ±1 in G_m factor"])

c("C27", "3.10 Gysin H^1(u_H) → H^3(u) is Poincaré dual of an isomorphism", "PROOF_STEP", "3.10",
  [282, 306], None, r"which is evidently an isomorphism",
  "Klingen ∩ (SL2×SL2) is Borel×SL2; (R^1 j'_*(V_a⊠Q))_η ≅ H^1(u_H,V_a⊠Q); the Gysin map H^1(u_H) → H^3(u) is Poincaré dual to restriction Q ≅ H^0(u,V_{a,0}) → H^0(u_H,V_a⊠Q) ≅ Q, an isomorphism.",
  [], [], ["C26"], [], "Poincaré duality in Lie algebra cohomology.", "NO", "Lie algebra cohomology duality not formalized here.", "informal",
  ["dim u = 3 vs dim u_H = 1: duality degrees 3−q vs 1−q"])

c("C28", "3.11 recap and smallest ambiguous (a,b)=(11,1)", "DERIVATION", "3.11",
  [308, 308], None, r"The smallest (a, b) satisfying both these conditions is (a, b) = (11, 1)",
  "Among even λ=(a,b) with a>b, the conditions s_{a−b+2}>0 and s_{a+b+4}>0 hold for weight a+b ≤ 12 only at (11,1); hence V_{11,1} is the unique local system of weight ≤ 12 with an ambiguity.",
  ["λ even", "a > b"], ["s_k"], ["C20", "C24", "C25"], [], "Table of s_k.", "YES", "s_k rendered by the classical formula.", "lean",
  ["s_{a−b+2} index", "weight ≤ 12 range"])

c("C29", "3.12 ambiguity for V_{11,1} resolved via [CLP23]", "PROOF_STEP", "3.12",
  [310, 310], None, r"We would obtain a nonzero summand",
  "If the Gysin map on S_12(−1) ⊂ H^1(A_{1,1},V_{11,1}) were zero, H^3(M_2,V_{11,1}) would contain S_12(−2), giving a pure weight-15 class in H^15(M_{2,12}) (Leray degeneration), which lifts to H^15 of the compactification and is not pushed from the boundary, contradicting [CLP23, Lemma 7.3].",
  [], [], ["C28", "C24"], ["[Del71, Cor 3.2.17]", "[CLP23, Lemma 7.3]"], "Contradiction via weights.", "NO", "Moduli of curves not in Mathlib.", "informal",
  ["H^3 vs H^2 of M_2", "weight 11+4=15", "degree 3+12=15", "Leray degeneration from Thm 1.15"])

c("C30", "Theorem 3.13: H^2(M_2,V_λ) for a+b ≤ 12", "THEOREM", "3.13",
  [312, 321], [221, 310], r"Let \( \lambda = (a, b) \) be even, and suppose that \( a + b \leq 12 \). Then",
  "For even λ=(a,b), a+b ≤ 12: H^2(M_2,V_λ) = Q(−a−2) if a>b>0 and a+b ∉ {8,12}; S_12(−1) if (a,b)=(10,0); 0 otherwise. Formal core: from the Gysin LES, H^2(M_2) = coker(Gysin_0) ⊕ ker(Gysin_1) with coker of dim s_{a+b+4}−1 when a=b even and s>0, the Eisenstein summand Q(−2−a) surviving iff b>0 and s_{a+b+4}=0, and the cusp summand S_{a−b+2}(−1−b) surviving iff s_{a−b+2}>0 and s_{a+b+4}=0 (by 3.12 at (11,1)); for a+b ≤ 12 these case conditions reduce exactly to the theorem's cases.",
  ["λ even", "a+b ≤ 12"], ["s_k"], ["C21", "C22", "C24", "C25", "C28", "C29"], [],
  "Gysin LES + 3.7, 3.9, 3.10, 3.12.", "PARTIALLY", "Formalized: the combinatorial case reduction with s_k by the classical formula.", "lean",
  ["excluded set {8,12}", "(10,0) twist −1 = −1−b", "b=0 Eisenstein case"])

c("C31", "3.14 H^3(M_2,V_λ) via Euler characteristics; Table 1", "APPLICATION", "3.14",
  [325, 325], None, r"For the reader’s edification we compile in Table 1",
  "Given H^1, H^2, H^3(M_2,V_λ) follows from Euler characteristics [FvdG04]; Table 1 lists H(M_2,V_λ) for |λ| ≤ 12.",
  [], [], ["C23", "C30"], ["[FvdG04]"], "Euler characteristic bookkeeping.", "NO", "Table 1 is absent from the manuscript.", "informal", ["Table 1 missing"])

c("C32", "3.15 earlier computation for |λ| ≤ 4", "APPLICATION", "3.15",
  [327, 327], None, r"was previously determined by the second named author",
  "H(M_2,V_λ) for |λ| ≤ 4 was determined in [Tom24] via Vassiliev–Gorinov.", [], [], [], ["[Tom24]"], "Citation.",
  "NO", "Citation.", "citation", ["consistency with Thm 3.8 (2,2)"])

c("C33", "3.17 status of Conjecture 3.16", "DERIVATION", "3.16–3.17",
  [329, 338], None, r"is either given by the expression in the conjecture, or it contains an additional summand",
  "For even λ with a+b ≥ 14, H^2(M_2,V_λ) equals Q(−b−1)^{s_{a+b+4}−1} (a=b even) or 0, possibly plus a summand of S_{a−b+2}(−b−1). Formal core: for a+b ≥ 14 even, s_{a+b+4} > 0, so the Gysin map on H^0 is nonzero (coker dim s−1) and the Eisenstein summand is killed (Watanabe/3.10).",
  ["λ even", "a+b ≥ 14"], ["s_k"], ["C22", "C24", "C25", "C30"], [], "Same LES bookkeeping as C30.", "PARTIALLY",
  "Formalized: positivity s_{a+b+4} > 0 for a+b ≥ 14 even.", "lean", ["s_k > 0 for all even k ≥ 18"])

c("C34", "3.18 Remark on endoscopic summand", "APPLICATION", "3.18",
  [340, 340], None, r"is precisely the part of cohomology coming from “endoscopy”",
  "The summand S_{a−b+2}(−1−b)^{s_{a+b+4}} of H^3(A_2,V_{a,b}) is endoscopic and supported in the interior, so boundary-stalk methods cannot detect it.", [], [], ["C24"], [], "Heuristic.",
  "NO", "Automorphic heuristic.", "informal", [])

c("C35", "3.19 first pure class at λ=(10,10), H^2(M_2,V_{10,10}) ≅ Q(−11)", "DERIVATION", "3.19",
  [342, 342], None, r"since 24 is the smallest weight for which the space of cusp forms of",
  "Pure-weight classes in H^2(M_2,V_{a,b}) occur only for a=b even (from the coker summand Q(−b−1)^{s_{2a+4}−1}); the first is λ=(10,10) because 24 is the smallest weight with s_k > 1; H^2(M_2,V_{10,10}) ≅ Q(−11). Formal core: s_24 = 2, s_k ≤ 1 for k < 24, hence the least even a with s_{2a+4} ≥ 2 is 10, and the multiplicity is s_24 − 1 = 1 with twist −b−1 = −11.",
  [], ["s_k"], ["C33"], ["[GP03]", "[PT14, Pet16]"], "Cusp form dimensions.", "YES", "s_k by the classical formula.", "lean",
  ["s_24 = 2", "weight a+b+2 purity bookkeeping"])

c("C36", "4.1 Hodge-theoretic properties of H(M_{2,n}) and H(H_{∞,n})", "APPLICATION", "4.1",
  [344, 344], None, r"The cohomology of \( M_{2,n} \) is mixed Tate for \( n < 10 \), but not for \( n \geq 10 \)",
  "H(H_{∞,n}) mixed Tate, direct sum of pure HS; H(M_{2,n}) mixed Tate iff n<10; for n<6 a direct sum of pure HS.", [], [], ["C30", "C31"], [], "Read off Table 1.",
  "NO", "Table 1 absent; Hodge theory not in Mathlib.", "informal", ["first non-Tate class S_12 at |λ|=10"])

c("C37", "4.3 h_λ is a rational function with controlled denominator", "APPLICATION", "4.3",
  [350, 356], None, r"is a rational function of \(Lt\), whose denominator is a product of factors",
  "Σ_i [H^i(H_∞,V_λ)] t^i is a rational function of Lt with denominator a product of (1+L^k t^k), k ≥ 1, and (1−Lt), of degree ≤ |λ| [BDPW23, Rem 10.0.12].", [], [], [], ["[BDPW23, Remark 10.0.12]"],
  "Citation.", "NO", "Citation.", "citation", ["degree bound"])

c("C38", "4.3 h_λ polynomial for |λ|<4, genuinely rational for |λ| ≥ 4", "PROPOSITION", "4.3",
  [356, 356], None, r"However, \(h_\lambda\) is genuinely a rational function for \(|\lambda| \geq 4\)",
  "h_λ is a polynomial for |λ| < 4 (Table 3) and is not a polynomial for every partition λ with |λ| ≥ 4; concretely, for every row λ of Table 4 (|λ| ∈ {4,5}), the tabulated numerator N_λ = h_λ·(1−Lt)(1+Lt) is not divisible by (1−Lt)(1+Lt) in Z[L,t].",
  [], ["h_λ l.350", "Table 4"], ["C37"], [], "Read off Table 4.", "YES", "Table 4 numerators rendered as polynomials in Z[L,t].", "lean",
  ["rows with h_λ = 0 in Table 4", "scope of 'λ' (Sp vs S_n)"])

c("C39", "Table 2: cohomology of M_{2,n}, n ≤ 5", "APPLICATION", "Table 2",
  [374, 396], None, r"Table 2. Cohomology of M₂,ₙ for n ≤ 5.",
  "The f_λ listed in Table 2 are the S_n-isotypic Poincaré–Hodge polynomials of M_{2,n} for |λ| ≤ 5.", [], [], ["C23", "C30", "C31", "C10"], [],
  "Leray degeneration + H(M_2,V_λ) + Gr H(F(C,n)).", "NO", "Requires the full computation.", "informal",
  ["weights within [k,2k]", "Euler characteristics e(M_{2,n})", "consistency with Thm 3.8 term L^3 t^5 at n=4"])

c("C40", "Table 3: cohomology of H_{∞,n}, n < 4", "APPLICATION", "Table 3",
  [398, 408], None, r"Table 3. Cohomology of H₍∞,ₙ₎ for n < 4.",
  "The h_λ listed in Table 3 are the S_n-isotypic Poincaré–Hodge polynomials of the stable cohomology of H_{g,n}, n < 4.", [], ["h_λ l.350"], ["C37"], ["[BDPW23]"],
  "Stable cohomology computation.", "NO", "Requires full computation.", "informal",
  ["sign of coefficients vs definition h_λ = Σ[H^i]t^i (classes of MHS are effective)"])

c("C41", "Table 4: cohomology of H_{∞,4}, H_{∞,5}", "APPLICATION", "Table 4",
  [410, 425], None, r"Table 4. Cohomology of H₍∞,₄₎ and H₍∞,₅₎.",
  "h_λ·(1−Lt)(1+Lt) for |λ| ∈ {4,5} are as tabulated.", [], ["h_λ"], ["C37"], ["[BDPW23]"], "Stable cohomology computation.",
  "NO", "Requires full computation.", "informal", ["effectivity of expanded coefficients", "denominator choice"])

RETARGET = {"C20", "C23", "C30", "C33", "C35"}
for x in C:
    if x["claim_id"] in RETARGET:
        x["verification_target"] = "informal"
        x["formalizable"] = "PARTIALLY"
        pass
    if x["claim_id"] in RETARGET:
        x["formalizability_note"] += (" Statement auditor (S1): UNFAITHFUL/SUB_STEP — the Lean file captured only the"
            " arithmetic core; a faithful statement needs the cohomology of local systems, not in Mathlib."
            " Retargeted to informal (Step 3c.3).")

for x in C:
    if x["claim_id"] == "C38":
        x["verification_target"] = "informal"
        x["formalizable"] = "PARTIALLY"
        x["formalizability_note"] += (" v1 (Table-4 rows only) rejected as WEAKENED_CONCLUSION (S1); v2 (universal over"
            " partitions, h_λ unconstrained off Table 4) rejected as VACUOUS (S2). h_λ for |λ| ≥ 6 is not defined by"
            " the paper, so no faithful statement exists. Retargeted to informal.")

claims = {"claims": C, "coverage_notes": [
    "Conjecture 3.16 (l. 329-336) is a conjecture, not an asserted claim; its status claim 3.17 is C33.",
    "Remark 2.4 (l. 90-99) is historical/methodological commentary with no mathematical assertion to check.",
    "Theorems 1.8, 1.10, 1.13, 1.15 are referenced but their statements are not in the manuscript; their proofs are C10 and C12.",
    "Table 1 is referenced (l. 325, 344) but absent from the manuscript.",
    "Coverage regex: 'Proof of Theorem 1.13' is reported to run to l. 165; the proof ends at l. 88 (Remark 2.4 and Section 3 follow). C12 covers l. 73-88.",
    "Coverage regex: Conjecture 3.16 flagged truncated_suspect; it is a conjecture (l. 329-336), its status 3.17 is C33 (l. 329-338).",
]}
out = HERE / "audit" / "claims.json"
out.write_text(json.dumps(claims, ensure_ascii=False, indent=1), encoding="utf-8")
print("wrote", out, len(C))
