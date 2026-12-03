"""Orchestrator helper: write the frozen-statement files Claims/<ID>.lean for paper 0003."""
import pathlib

OUT = pathlib.Path(r"C:\Users\Iacopo\Documents\Github\Wittgenstein\MATH_VERIFICATION\Paper\Paper\Audit\P0003OrchestrateMathV5Bal\Claims")
F = {}


def put(cid, head, body):
    F[cid] = f"import Mathlib\n\n/-!\n{head.strip()}\n-/\n\nnamespace PaperAudit.{cid}\n\n{body.strip()}\n\nend PaperAudit.{cid}\n"


P3 = """Encoding: Gal(k~/k) = <γ, x, y> is a free Z_p-module written multiplicatively in the paper; here
it is `Fin 3 → ℤ_[p]` with basis order (γ, x, y), so `γ x^a y^b` is the vector `![1, a, b]` and
`x^{-1}` is `![0, -1, 0]`. A Z_p-linear endomorphism is given by its values on the basis."""
P4 = """Encoding: Gal(k~/k) = <γ, x, y, z> is a free Z_p-module written multiplicatively in the paper;
here it is `Fin 4 → ℤ_[p]` with basis order (γ, x, y, z), so `γ x^a y^b z^c` is `![1, a, b, c]`."""

put("C15", '''Claim C15 — Corollary 2.2.3 (arithmetic step), §2.2, paper lines 121–127.

Verbatim: "dim_{F_p} A(F)/p ≤ (1 + √(1 + 8(r_1(F) + r_2(F) + ν − 1)))/2"

Translation: the corollary's proof (l. 118) gives a surjection from E(F) ⊗ Z_p, whose F_p-dimension
modulo p is r := r_1 + r_2 + ν − 1, onto A(F) ∧ A(F), whose dimension modulo p is d(d−1)/2 with
d = dim A(F)/p. This file states the arithmetic consequence: d(d−1)/2 ≤ r ⇒ d ≤ (1+√(1+8r))/2.
d and r are natural numbers; the comparison is done in ℝ to avoid truncated subtraction.
Deviations from the paper: only the arithmetic step is formalised.''',
'''def claim : Prop :=
  ∀ d r : ℕ, ((d : ℝ) * ((d : ℝ) - 1)) / 2 ≤ (r : ℝ) →
    (d : ℝ) ≤ (1 + Real.sqrt (1 + 8 * (r : ℝ))) / 2''')

put("C98", '''Claim C98 — Proposition 2.4.1 (ii), numeric bound, §2.4, paper lines 234–238.

Verbatim: "dim_{F_p} A(k)/pA(k) ≤ (1+√(4[k:Q]−7))/2 < 3 by Corollary 2.2.3 and (i)."

Translation: for a CM-field k of degree n = [k:Q] split at p: r_1 = 0, r_2 = n/2, ν = 0, so the
quantity 1 + 8(r_1 + r_2 + ν − 1) of Cor. 2.2.3 equals 4n − 7; by (i), n ≤ 6; n is even and ≥ 2.
The claim: the substitution is right, (1 + √(4n − 7))/2 < 3, and hence a natural number d bounded by
it is ≤ 2. Computations in ℝ.
Deviations from the paper: "n even, 2 ≤ n" is implicit (n = [k:Q] of a CM-field).''',
'''def claim : Prop :=
  ∀ n : ℕ, n % 2 = 0 → 2 ≤ n → n ≤ 6 →
    (1 + 8 * ((0 : ℝ) + (n : ℝ) / 2 + 0 - 1) = 4 * (n : ℝ) - 7) ∧
    (1 + Real.sqrt (4 * (n : ℝ) - 7)) / 2 < 3 ∧
    (∀ d : ℕ, (d : ℝ) ≤ (1 + Real.sqrt (4 * (n : ℝ) - 7)) / 2 → d ≤ 2)''')

put("C27", f'''Claim C27 — Lemma 3.1.3 (orbit computation), §3.1, paper lines 292–293, proof 299–317.

Verbatim: "D_q = <γ x^a y^b> × <y>, D_p̄ = <γ x^{{a−b}} y^{{a+b}}> × <x^{{−1}}>, D_q̄ = <γ x^{{−b}} y^a> × <y^{{−1}}>"

{P3}
σ|_k acts Z_p-linearly with σ(x) = y (definition of y, l. 299), σ(y) = σ²(x) = x^{{-1}} (σ² is complex
conjugation acting as −1 on X(k_cyc), l. 299), and σ(γ) = γ x^a y^b (l. 317). The inertia generators
of D_p̄ and D_q̄ are σ²(γ) and σ³(γ) (eq. (3.1)). The claim: σ²(γ) = γ x^{{a−b}} y^{{a+b}} and
σ³(γ) = γ x^{{−b}} y^a.
Deviations from the paper: none (only the algebraic content of the displayed formulas).''',
'''/-- σ|_k on Gal(k~/k) = Z_p^3 (basis γ, x, y). -/
noncomputable def sigma {p : ℕ} [Fact p.Prime] (a b : ℤ_[p]) (v : Fin 3 → ℤ_[p]) : Fin 3 → ℤ_[p] :=
  v 0 • ![1, a, b] + v 1 • ![0, 0, 1] + v 2 • ![0, -1, 0]

def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime] (a b : ℤ_[p]),
    sigma a b (sigma a b ![1, 0, 0]) = ![1, a - b, a + b] ∧
    sigma a b (sigma a b (sigma a b ![1, 0, 0])) = ![1, -b, a]''')

put("C30", '''Claim C30 — consequence of Corollary 3.1.5 used for Theorem 1.1.1, §3.1, paper lines 419–421.

Verbatim: "If A(k) is cyclic, then we can easily check a + b ≢ 0 mod p by Corollary 3.1.5 … in the
case where dim_{F_p} A(k)/pA(k) = 2, we know that a + b ≡ 0 mod p"

Translation: by Cor. 3.1.5, A(k) cyclic ⟺ a ≢ 0, b ≢ 0, a² + b² ≡ 0, and dim = 2 ⟺ a ≡ b ≡ 0
(mod p). Residues mod p are elements of `ZMod p`. The claim: under the first condition a + b ≢ 0,
under the second a + b ≡ 0.
Deviations from the paper: p odd (standing assumption, l. 58).''',
'''def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime], p ≠ 2 → ∀ a b : ZMod p,
    (a ≠ 0 → b ≠ 0 → a ^ 2 + b ^ 2 = 0 → a + b ≠ 0) ∧
    (a = 0 → b = 0 → a + b = 0)''')

put("C35", f'''Claim C35 — Lemma 3.1.8 (action of J), §3.1, paper line 431.

Verbatim: "J(γ x^a) = γ x^a · x^{{-a-b}} y^{{a+b}} ∈ ⟨γ x^a, x y^{{-1}}⟩."

{P3}
J = (σ|_k)² is the Z_p-linear map with J(x) = x^{{-1}}, J(y) = y^{{-1}}, J(γ) = σ²(γ) = γ x^{{a−b}} y^{{a+b}}
(Lemma 3.1.3); here J is defined directly as σ ∘ σ with σ as in C27. The claim: the displayed equality
holds, and J(γ x^a) lies in the Z_p-span of γ x^a and x y^{{-1}}.
Deviations from the paper: none.''',
'''noncomputable def sigma {p : ℕ} [Fact p.Prime] (a b : ℤ_[p]) (v : Fin 3 → ℤ_[p]) : Fin 3 → ℤ_[p] :=
  v 0 • ![1, a, b] + v 1 • ![0, 0, 1] + v 2 • ![0, -1, 0]

/-- Complex conjugation J = σ². -/
noncomputable def J {p : ℕ} [Fact p.Prime] (a b : ℤ_[p]) (v : Fin 3 → ℤ_[p]) : Fin 3 → ℤ_[p] :=
  sigma a b (sigma a b v)

def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime] (a b : ℤ_[p]),
    J a b ![1, a, 0] = ![1, a, 0] + ![0, -a - b, a + b] ∧
    J a b ![1, a, 0] ∈ Submodule.span ℤ_[p] ({![1, a, 0], ![0, 1, -1]} : Set (Fin 3 → ℤ_[p]))''')

put("C42", f'''Claim C42 — Lemma 3.2.1 (computation), §3.2, paper lines 564–576.

Verbatim: "σ(γ) = γ x^a y^c, τ(γ) = γ x^b y^d. Since both σ² and τ² are the identity map, we have
γ = σ²(γ) = γ x^{{a+c}} y^{{a+c}} and γ = τ²(γ) = γ x^{{b−d}} y^{{d−b}}, which yield c = −a and d = b."
and the resulting D_p̄ = <γ x^{{a+b}} y^{{b−a}}> × <x^{{−1}}> (inertia generator στ(γ)).

{P3}
σ(x) = y (definition), σ(y) = σ²(x) = x, τ(x) = y^{{-1}}, τ(y) = τ(σ(x)) = στ(x) = x^{{-1}}
(στ = J acts as −1, l. 564), σ(γ) = γ x^a y^c, τ(γ) = γ x^b y^d.
The claim: σ ∘ σ = id forces c = −a; τ ∘ τ = id forces d = b; and then σ(τ(γ)) = γ x^{{a+b}} y^{{b−a}}.
Deviations from the paper: none.''',
'''noncomputable def sigma {p : ℕ} [Fact p.Prime] (a c : ℤ_[p]) (v : Fin 3 → ℤ_[p]) : Fin 3 → ℤ_[p] :=
  v 0 • ![1, a, c] + v 1 • ![0, 0, 1] + v 2 • ![0, 1, 0]

noncomputable def tau {p : ℕ} [Fact p.Prime] (b d : ℤ_[p]) (v : Fin 3 → ℤ_[p]) : Fin 3 → ℤ_[p] :=
  v 0 • ![1, b, d] + v 1 • ![0, 0, -1] + v 2 • ![0, -1, 0]

def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime] (a b c d : ℤ_[p]),
    ((∀ v, sigma a c (sigma a c v) = v) → c = -a) ∧
    ((∀ v, tau b d (tau b d v) = v) → d = b) ∧
    (c = -a → d = b → sigma a c (tau b d ![1, 0, 0]) = ![1, a + b, b - a])''')

put("C50", f'''Claim C50 — Lemma 4.1.4 (orbit computation), §4.1, paper lines 660–663, proof 667–678.

Verbatim: "D̃₁ = ⟨γx^{{a-b-c}}y^{{a+b-c}}z^{{a+b+c}}⟩ × ⟨x^{{-1}}⟩, D₂ = ⟨γx^{{-b-c}}y^{{a-c}}z^{{a+b}}⟩ × ⟨y^{{-1}}⟩,
D̃₂ = ⟨γx^a y^b z^c⟩ × ⟨y⟩, D₃ = ⟨γx^{{a-c}}y^{{a+b}}z^{{b+c}}⟩ × ⟨z⟩, D̃₃ = ⟨γx^{{-b}}y^{{-c}}z^a⟩ × ⟨z^{{-1}}⟩"

{P4}
σ|_k acts with σ(x) = y, σ(y) = z (definitions, l. 667), σ(z) = σ³(x) = x^{{-1}} (σ³ is complex
conjugation, acting as −1, l. 667) and σ(γ) = γ x^a y^b z^c (l. 678). By l. 669–670 the inertia
generators are σ(γ) [D̃₂], σ²(γ) [D₃], σ³(γ) [D̃₁], σ⁴(γ) [D₂], σ⁵(γ) [D̃₃].
The claim: σ^k(γ) for k = 2,…,5 are the displayed vectors.
Deviations from the paper: none.''',
'''noncomputable def sigma {p : ℕ} [Fact p.Prime] (a b c : ℤ_[p]) (v : Fin 4 → ℤ_[p]) : Fin 4 → ℤ_[p] :=
  v 0 • ![1, a, b, c] + v 1 • ![0, 0, 1, 0] + v 2 • ![0, 0, 0, 1] + v 3 • ![0, -1, 0, 0]

def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime] (a b c : ℤ_[p]),
    let s := sigma a b c
    let γ : Fin 4 → ℤ_[p] := ![1, 0, 0, 0]
    s (s γ) = ![1, a - c, a + b, b + c] ∧
    s (s (s γ)) = ![1, a - b - c, a + b - c, a + b + c] ∧
    s (s (s (s γ))) = ![1, -b - c, a - c, a + b] ∧
    s (s (s (s (s γ)))) = ![1, -b, -c, a]''')

put("C52", '''Claim C52 — Corollary 4.1.6, determinant identity, §4.1, paper lines 689 and 741–745.

Verbatim: "|A| := (a − b + c)((a² + bc) + (b² − ac) + (c² + ab))" … "Put A := [[a, b, c], [−c, a, b],
[−b, −c, a]]. Then the determinant of A coincides with |A|."

Translation: a, b, c ∈ Z_p (`ℤ_[p]`).
Deviations from the paper: none.''',
'''def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime] (a b c : ℤ_[p]),
    Matrix.det !![a, b, c; -c, a, b; -b, -c, a] =
      (a - b + c) * ((a ^ 2 + b * c) + (b ^ 2 - a * c) + (c ^ 2 + a * b))''')

put("C53", '''Claim C53 — Corollary 4.1.6, rank characterisation of A' (as printed), §4.1, lines 716–739.

Verbatim: "there is a linear map ⟨γ, x, y, z⟩ → ⟨γ, x, y, z⟩ whose cokernel is A(k) and whose
representation matrix is A'. So, it suffices to consider the rank of A'‾ := A' mod p:
A(k) = 0 ⟺ rank A'‾ = 3"

Translation: A' = [[1,0,0,0],[0,a,b,c],[0,−c,a,b],[0,−b,−c,a]] (l. 723–728). A(k) is the cokernel of
A' over Z_p, so A(k) = 0 ⟺ A' is invertible over Z_p ⟺ det(A' mod p) ≠ 0. Residues a, b, c ∈ ZMod p
range over all values. The claim formalises the first line of the displayed trichotomy:
det(A'‾) ≠ 0 ⟺ rank(A'‾) = 3.
Deviations from the paper: "A(k) = 0" is rendered as "det(A' mod p) ≠ 0" (cokernel of a square
matrix over the local ring Z_p is zero iff its determinant is a unit); only the first of the three
lines is formalised.''',
'''/-- The presentation matrix A' of l. 723–728, reduced mod p. -/
def Aprime {p : ℕ} (a b c : ZMod p) : Matrix (Fin 4) (Fin 4) (ZMod p) :=
  !![1, 0, 0, 0; 0, a, b, c; 0, -c, a, b; 0, -b, -c, a]

def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime], p ≠ 2 → ∀ a b c : ZMod p,
    ((Aprime a b c).det ≠ 0 ↔ (Aprime a b c).rank = 3)''')

put("C56", '''Claim C56 — Lemma 4.1.7, determinant identities, §4.1, paper lines 751–759.

Verbatim: "det [[a, c], [−b−c, a+b]] = (a² + bc) + (c² + ab) ≠ 0" and, for
⟨γ, x, y^b z^c, y^{a−c} z^{a+b}⟩, "(b² − ac) + (c² + ab) ≠ 0".

Translation: the two 2×2 determinants equal the stated expressions (a, b, c ∈ Z_p). The second
determinant is that of the exponent matrix [[b, c], [a−c, a+b]] of y^b z^c and y^{a−c} z^{a+b}.
Deviations from the paper: the "≠ 0" parts are the lemma's conclusion (from [7]), reviewed
informally (C55), not part of this identity.''',
'''def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime] (a b c : ℤ_[p]),
    Matrix.det !![a, c; -b - c, a + b] = (a ^ 2 + b * c) + (c ^ 2 + a * b) ∧
    Matrix.det !![b, c; a - c, a + b] = (b ^ 2 - a * c) + (c ^ 2 + a * b)''')

put("C57", '''Claim C57 — Lemma 4.1.8, |K| identity, §4.1, paper line 766.

Verbatim: "|K| := (a+b+c)^3 + (a+b−c)^3 = 2(a+b)((a+b)^2 + 3c^2)."

Translation: a, b, c ∈ Z_p.
Deviations from the paper: none.''',
'''def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime] (a b c : ℤ_[p]),
    (a + b + c) ^ 3 + (a + b - c) ^ 3 = 2 * (a + b) * ((a + b) ^ 2 + 3 * c ^ 2)''')

put("C59", '''Claim C59 — Lemma 4.1.8 proof, determinant of the 3×3 block, §4.1, paper lines 832–838.

Verbatim: "−det [[a+b−c, 0, −a−b−c], [a+b+c, a+b−c, 0], [0, a+b+c, −a−b+c]] = (a+b+c)^3 + (a+b−c)^3"

Translation: a, b, c ∈ Z_p. (The trailing "≡ 0 (mod p)" at l. 838 is a different matter, reviewed
informally.)
Deviations from the paper: none.''',
'''def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime] (a b c : ℤ_[p]),
    -Matrix.det !![a + b - c, 0, -a - b - c; a + b + c, a + b - c, 0; 0, a + b + c, -a - b + c] =
      (a + b + c) ^ 3 + (a + b - c) ^ 3''')

put("C65", '''Claim C65 — Lemma 4.2.2 (i), congruences AS PRINTED, §4.2, paper line 881.

Verbatim: "Substituting c ≡ b−a in |K|, we obtain |K| ≡ 8(a + b)(a − ab + b^2). On the other hand,
all of a^2 + bc, b^2 − ac and c^2 + ab are congruent to a − ab + b^2 mod p."

Translation: e ≠ 0 means a − b + c ≡ 0 (mod p), i.e. c ≡ b − a. Residues in `ZMod p`, p odd prime.
|K| = 2(a+b)((a+b)^2 + 3c^2) (Lemma 4.1.8). The expression "a − ab + b^2" is formalised exactly as
printed (first term a, not a^2).
Deviations from the paper: none (as-printed reading).''',
'''def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime], p ≠ 2 → ∀ a b c : ZMod p, a - b + c = 0 →
    2 * (a + b) * ((a + b) ^ 2 + 3 * c ^ 2) = 8 * (a + b) * (a - a * b + b ^ 2) ∧
    a ^ 2 + b * c = a - a * b + b ^ 2 ∧
    b ^ 2 - a * c = a - a * b + b ^ 2 ∧
    c ^ 2 + a * b = a - a * b + b ^ 2''')

put("C66", '''Claim C66 — Lemma 4.2.2 (i), congruences with the intended reading a², §4.2, lines 881–883.

Verbatim: "|K| ≡ 8(a + b)(a − ab + b^2) … all of a^2 + bc, b^2 − ac and c^2 + ab are congruent to
a − ab + b^2 mod p. Hence a − ab + b^2 ≢ 0 by Lemma 4.1.6, so |K| ≢ 0."

Translation: as C65 but reading the printed "a − ab + b^2" as a^2 − ab + b^2. The final step: if
a + b ≢ 0 and a^2 − ab + b^2 ≢ 0 then |K| ≢ 0 (needs 8 ≢ 0, p odd).
Deviations from the paper: "a" read as "a^2" in "a − ab + b^2" (typo reading).''',
'''def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime], p ≠ 2 → ∀ a b c : ZMod p, a - b + c = 0 →
    2 * (a + b) * ((a + b) ^ 2 + 3 * c ^ 2) = 8 * (a + b) * (a ^ 2 - a * b + b ^ 2) ∧
    a ^ 2 + b * c = a ^ 2 - a * b + b ^ 2 ∧
    b ^ 2 - a * c = a ^ 2 - a * b + b ^ 2 ∧
    c ^ 2 + a * b = a ^ 2 - a * b + b ^ 2 ∧
    (a + b ≠ 0 → a ^ 2 - a * b + b ^ 2 ≠ 0 → 2 * (a + b) * ((a + b) ^ 2 + 3 * c ^ 2) ≠ 0)''')

put("C67", '''Claim C67 — Lemma 4.2.2 (ii), congruences, §4.2, paper lines 884–888.

Verbatim: "If c ≡ 0, then |K| ≡ 2(a+b)^3 ≢ 0, since a + b ≢ 0. Suppose that c ≢ 0, then substituting
a^2 ≡ −bc−(c^2 + ab) and b^2 ≡ ac−(c^2+ab) in |K|, we obtain |K| ≡ 2(a+b) c(a−b+c). Since
a−b+c ≢ 0 and a+b ≢ 0, we obtain |K| ≢ 0"

Translation: residues in `ZMod p`, p odd prime; hypotheses (a^2+bc)+(c^2+ab) ≡ 0 and
(b^2−ac)+(c^2+ab) ≡ 0 (l. 879); |K| = 2(a+b)((a+b)^2+3c^2).
Deviations from the paper: none.''',
'''def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime], p ≠ 2 → ∀ a b c : ZMod p,
    (a ^ 2 + b * c) + (c ^ 2 + a * b) = 0 → (b ^ 2 - a * c) + (c ^ 2 + a * b) = 0 →
    (c = 0 → 2 * (a + b) * ((a + b) ^ 2 + 3 * c ^ 2) = 2 * (a + b) ^ 3) ∧
    2 * (a + b) * ((a + b) ^ 2 + 3 * c ^ 2) = 2 * (a + b) * c * (a - b + c) ∧
    (a - b + c ≠ 0 → a + b ≠ 0 → 2 * (a + b) * ((a + b) ^ 2 + 3 * c ^ 2) ≠ 0)''')

put("C69", '''Claim C69 — Lemma 4.2.3 (i), identities, §4.2.1, paper lines 926–937.

Verbatim: "x^{-b-c}y^{a-c}z^{a+b} = (xy)^{a-c}(xz^{-1})^{-a-b}", "x^{a-c}y^{a+b}z^{b+c} =
(xy)^{a+b}(xz^{-1})^{-b-c}", "(x^{a-c}y^{a+b}z^{b+c})^{a+b} = (xy)^{(a^2+bc)+(b^2-ac)+(c^2+ab)}
(x^{-b-c}y^{a-c}z^{a+b})^{b+c}"

Translation: X(k_cyc) = <x, y, z> ≅ Z_p^3 written additively as `Fin 3 → ℤ_[p]` with basis order
(x, y, z); xy = ![1,1,0], xz^{-1} = ![1,0,-1].
Deviations from the paper: none.''',
'''def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime] (a b c : ℤ_[p]),
    (![-b - c, a - c, a + b] : Fin 3 → ℤ_[p]) =
        (a - c) • ![1, 1, 0] + (-a - b) • ![1, 0, -1] ∧
    (![a - c, a + b, b + c] : Fin 3 → ℤ_[p]) =
        (a + b) • ![1, 1, 0] + (-b - c) • ![1, 0, -1] ∧
    (a + b) • (![a - c, a + b, b + c] : Fin 3 → ℤ_[p]) =
        ((a ^ 2 + b * c) + (b ^ 2 - a * c) + (c ^ 2 + a * b)) • ![1, 1, 0] +
          (b + c) • ![-b - c, a - c, a + b]''')

put("C79", '''Claim C79 — Remark 4.3.2, §4.3, paper lines 1099–1105.

Verbatim: "assume that p = 3, A(k) is cyclic and a + b ≡ 0. Then, by Corollary 4.1.6(ii), we have
0 ≡ |A| ≡ (c−a)^3 ≡ c−a. From this, we obtain a^2 + bc ≡ b^2 − ac ≡ c^2 + ab ≡ 0."

Translation: residues in `ZMod 3`; |A| = (a−b+c)((a^2+bc)+(b^2−ac)+(c^2+ab)) (l. 689).
The claim: if a + b = 0 then |A| = (c−a)^3 = c − a, and c − a = 0 forces the three minors to vanish.
Deviations from the paper: none.''',
'''def claim : Prop :=
  ∀ a b c : ZMod 3, a + b = 0 →
    (a - b + c) * ((a ^ 2 + b * c) + (b ^ 2 - a * c) + (c ^ 2 + a * b)) = (c - a) ^ 3 ∧
    (c - a) ^ 3 = c - a ∧
    (c - a = 0 → a ^ 2 + b * c = 0 ∧ b ^ 2 - a * c = 0 ∧ c ^ 2 + a * b = 0)''')

put("C80", '''Claim C80 — §4.3, a − c ≢ 0 and b + c ≢ 0, paper lines 1107–1113.

Verbatim: "since a + b ≡ 0, we have a^2 + bc ≡ a(a−c), b^2 − ac ≡ a(a−c), c^2 + ab ≡ (c+a)(c−a). By
Corollary 4.1.6(ii), we obtain a − c ≢ 0, so b + c ≢ 0."

Translation: residues in `ZMod p`, p odd prime. Cor. 4.1.6(ii) supplies "one of the three minors is
non-zero" (a hypothesis here).
Deviations from the paper: none.''',
'''def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime], p ≠ 2 → ∀ a b c : ZMod p, a + b = 0 →
    a ^ 2 + b * c = a * (a - c) ∧
    b ^ 2 - a * c = a * (a - c) ∧
    c ^ 2 + a * b = (c + a) * (c - a) ∧
    ((a ^ 2 + b * c ≠ 0 ∨ b ^ 2 - a * c ≠ 0 ∨ c ^ 2 + a * b ≠ 0) → a - c ≠ 0 ∧ b + c ≠ 0)''')

put("C82", f'''Claim C82 — Lemma 4.3.3 (i), J identity, §4.3, paper line 1130.

Verbatim: "J(γ) = γ x^{{a-b-c}} y^{{a+b-c}} z^{{a+b+c}} = γ · x^{{a-b-c}} · (y z^{{-1}})^{{a+b-c}} · z^{{2(a+b)}}
∈ ⟨γ, x, y z^{{-1}}, z^{{a+b}}⟩."

{P4}
Deviations from the paper: none.''',
'''def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime] (a b c : ℤ_[p]),
    (![1, a - b - c, a + b - c, a + b + c] : Fin 4 → ℤ_[p]) =
        ![1, 0, 0, 0] + (a - b - c) • ![0, 1, 0, 0] + (a + b - c) • ![0, 0, 1, -1] +
          (2 * (a + b)) • ![0, 0, 0, 1] ∧
    (![1, a - b - c, a + b - c, a + b + c] : Fin 4 → ℤ_[p]) ∈
      Submodule.span ℤ_[p]
        ({![1, 0, 0, 0], ![0, 1, 0, 0], ![0, 0, 1, -1], ![0, 0, 0, a + b]} : Set (Fin 4 → ℤ_[p]))''')

put("C87", f'''Claim C87 — equation (4.5), §4.3, paper lines 1167–1169.

Verbatim: "k_∞ ↔ ⟨γ x^{{a−c}}, xy^{{−1}}z, xy⟩ = ⟨J(γ)γ, xy^{{−1}}z, xy⟩."

{P4}
J(γ) = γ x^{{a−b−c}} y^{{a+b−c}} z^{{a+b+c}} (Lemma 4.1.4, D̄₁; l. 1130), so J(γ)γ = γ² x^{{a−b−c}} y^{{a+b−c}}
z^{{a+b+c}} = ![2, a−b−c, a+b−c, a+b+c]. ⟨…⟩ is the Z_p-submodule generated (l. 56).
Hypotheses of §4.3 on the parameters: a + b ≡ 0 (mod p) with m = ord_p(a+b) finite (so a + b ≠ 0
and ‖a+b‖ < 1), a − c and b + c units (l. 1110).
Deviations from the paper: the other hypotheses of §4.3 (dim A(k)/p ≤ 1, Cor. 4.1.6(ii)) constrain
which (a, b, c) occur; they are not included — the asserted equality of submodules involves a, b, c
only.''',
'''def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime], p ≠ 2 → ∀ a b c : ℤ_[p],
    a + b ≠ 0 → ‖a + b‖ < 1 → ‖a - c‖ = 1 → ‖b + c‖ = 1 →
    Submodule.span ℤ_[p]
        ({![1, a - c, 0, 0], ![0, 1, -1, 1], ![0, 1, 1, 0]} : Set (Fin 4 → ℤ_[p])) =
      Submodule.span ℤ_[p]
        ({![2, a - b - c, a + b - c, a + b + c], ![0, 1, -1, 1], ![0, 1, 1, 0]} :
          Set (Fin 4 → ℤ_[p]))''')

put("C90", '''Claim C90 — Lemma 4.4.2, §4.4, paper lines 1181–1203.

Verbatim: "(i) All of a, b, c are not congruent to 0. (ii) a + b + c ≢ 0, a + b − c ≢ 0."
under "one of a, b, c is not congruent to 0 and a^2 + bc ≡ b^2 − ac ≡ c^2 + ab ≡ 0" (l. 1181–1183).

Translation: residues in `ZMod p`, p odd prime. "All of a, b, c are not congruent to 0" is read as
"none of a, b, c is ≡ 0" (as the proof shows).
Deviations from the paper: none.''',
'''def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime], p ≠ 2 → ∀ a b c : ZMod p,
    ¬ (a = 0 ∧ b = 0 ∧ c = 0) →
    a ^ 2 + b * c = 0 → b ^ 2 - a * c = 0 → c ^ 2 + a * b = 0 →
    (a ≠ 0 ∧ b ≠ 0 ∧ c ≠ 0) ∧ (a + b + c ≠ 0 ∧ a + b - c ≠ 0)''')

put("C92", f'''Claim C92 — Lemma 4.4.3 (ii), §4.4, paper lines 1217 and 1264–1297.

Verbatim: "(ii) The complex conjugation J acts on ⟨γ, x, y, z⟩/Z as −1." Proof: "It suffices to show
J(γ)γ ∈ Z … This implies ⟨Z, J(γ)γ⟩ = Z".

{P4}
Z is the Z_p-span of g1 = γ^{{a+b+c}} x^{{a(a+b+c)}} y^{{c(a+b−c)}} z^{{c(a+b+c)}} and
g2 = x^{{(a+b+c)^2}} y^{{−(a+b−c)^2}} z^{{−(a+b−c)(a+b+c)}} (Lemma 4.4.3(i)); J(γ)γ = ![2, a−b−c, a+b−c, a+b+c].
a + b + c is a unit (Lemma 4.4.2(ii)), i.e. ‖a+b+c‖ = 1. The claim is the key step: J(γ)γ ∈ Z.
Deviations from the paper: Z is taken as the span of the two generators of (i) (the equality Z = Z'
of (i) is reviewed separately, C91).''',
'''def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime], p ≠ 2 → ∀ a b c : ℤ_[p], ‖a + b + c‖ = 1 →
    (![2, a - b - c, a + b - c, a + b + c] : Fin 4 → ℤ_[p]) ∈
      Submodule.span ℤ_[p]
        ({![a + b + c, a * (a + b + c), c * (a + b - c), c * (a + b + c)],
          ![0, (a + b + c) ^ 2, -(a + b - c) ^ 2, -(a + b - c) * (a + b + c)]} :
          Set (Fin 4 → ℤ_[p]))''')

OUT.mkdir(parents=True, exist_ok=True)
for k, v in F.items():
    if k not in ('C27','C35','C42','C50'): continue
    (OUT / f"{k}.lean").write_text(v, encoding="utf-8")
print(len(F), sorted(F))
