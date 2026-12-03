import Mathlib

/-!
Claim C92 — Lemma 4.4.3 (ii), §4.4, paper lines 1217 and 1264–1297.

Verbatim: "(ii) The complex conjugation J ∈ Gal(k/k^+) acts on ⟨γ, x, y, z⟩/Z as −1." Proof: "It
suffices to show J(γ)γ ∈ Z … This implies ⟨Z, J(γ)γ⟩ = Z".

Encoding: Gal(k~/k) = <γ, x, y, z> is a free Z_p-module written multiplicatively in the paper;
here it is `Fin 4 → ℤ_[p]` with basis order (γ, x, y, z), so `γ x^a y^b z^c` is `![1, a, b, c]`.
J is the Z_p-linear map with J(γ) = γ x^{a−b−c} y^{a+b−c} z^{a+b+c} (Lemma 4.1.4, D̄₁; l. 1264) and
J(x) = x^{-1}, J(y) = y^{-1}, J(z) = z^{-1} (J acts on X(k_cyc) as −1, l. 667).
Z is the Z_p-span of g1 = γ^{a+b+c} x^{a(a+b+c)} y^{c(a+b−c)} z^{c(a+b+c)} and
g2 = x^{(a+b+c)^2} y^{−(a+b−c)^2} z^{−(a+b−c)(a+b+c)} (Lemma 4.4.3(i)).
"J acts on ⟨γ,x,y,z⟩/Z as −1" means: Z is J-stable and J v ≡ −v (mod Z) for every v, i.e.
J v + v ∈ Z for all v (this already implies J-stability of Z, since J z' = (J z' + z') − z').
a + b + c is a unit (Lemma 4.4.2(ii)), i.e. ‖a+b+c‖ = 1.
Version 2: revised after the statement audit (v1 stated only the proof step J(γ)γ ∈ Z).
Deviations from the paper: Z is taken as the span of the two generators of (i) (the equality Z = Z'
of (i) is reviewed separately, C91).
-/

namespace PaperAudit.C92

/-- Complex conjugation J on Gal(k~/k) = Z_p^4 (basis γ, x, y, z). -/
noncomputable def J {p : ℕ} [Fact p.Prime] (a b c : ℤ_[p]) (v : Fin 4 → ℤ_[p]) : Fin 4 → ℤ_[p] :=
  v 0 • ![1, a - b - c, a + b - c, a + b + c] + v 1 • ![0, -1, 0, 0] + v 2 • ![0, 0, -1, 0] +
    v 3 • ![0, 0, 0, -1]

/-- The submodule Z of Lemma 4.4.3(i). -/
noncomputable def Z {p : ℕ} [Fact p.Prime] (a b c : ℤ_[p]) : Submodule ℤ_[p] (Fin 4 → ℤ_[p]) :=
  Submodule.span ℤ_[p]
    ({![a + b + c, a * (a + b + c), c * (a + b - c), c * (a + b + c)],
      ![0, (a + b + c) ^ 2, -(a + b - c) ^ 2, -(a + b - c) * (a + b + c)]} :
      Set (Fin 4 → ℤ_[p]))

def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime], p ≠ 2 → ∀ a b c : ℤ_[p], ‖a + b + c‖ = 1 →
    ∀ v : Fin 4 → ℤ_[p], J a b c v + v ∈ Z a b c

end PaperAudit.C92

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C92.lean): DO NOT EDIT ====

namespace PaperAudit.C92

theorem key1 {R : Type*} [CommRing R] (a b c t : R) (h : t * (a + b + c) = 1) :
    (![2, a - b - c, a + b - c, a + b + c] : Fin 4 → R) =
      t • ((2 : R) • (![a + b + c, a * (a + b + c), c * (a + b - c), c * (a + b + c)] : Fin 4 → R) -
        ![0, (a + b + c) ^ 2, -(a + b - c) ^ 2, -(a + b - c) * (a + b + c)]) := by
  ext i
  fin_cases i <;> simp <;>
    first
    | linear_combination (-2 : R) * h
    | linear_combination (-(a - b - c)) * h
    | linear_combination (-(a + b - c)) * h
    | linear_combination (-(a + b + c)) * h

theorem key2 {R : Type*} [CommRing R] (a b c : R) (v : Fin 4 → R) :
    v 0 • (![1, a - b - c, a + b - c, a + b + c] : Fin 4 → R) + v 1 • ![0, -1, 0, 0] +
      v 2 • ![0, 0, -1, 0] + v 3 • ![0, 0, 0, -1] + v =
    v 0 • (![2, a - b - c, a + b - c, a + b + c] : Fin 4 → R) := by
  ext i
  fin_cases i <;> simp <;> ring1

theorem proved : claim := by
  intro p hp _ a b c hs v
  have hu : IsUnit (a + b + c) := PadicInt.isUnit_iff.mpr hs
  obtain ⟨u, hu'⟩ := hu
  have m1 : (![a + b + c, a * (a + b + c), c * (a + b - c), c * (a + b + c)] : Fin 4 → ℤ_[p]) ∈
      Z a b c := Submodule.subset_span (by simp)
  have m2 : (![0, (a + b + c) ^ 2, -(a + b - c) ^ 2, -(a + b - c) * (a + b + c)] :
      Fin 4 → ℤ_[p]) ∈ Z a b c := Submodule.subset_span (by simp)
  have hi : (↑u⁻¹ : ℤ_[p]) * (a + b + c) = 1 := by rw [← hu']; exact u.inv_mul
  have hw : (![2, a - b - c, a + b - c, a + b + c] : Fin 4 → ℤ_[p]) ∈ Z a b c := by
    rw [key1 a b c _ hi]
    exact Submodule.smul_mem _ _ (Submodule.sub_mem _ (Submodule.smul_mem _ _ m1) m2)
  have := key2 a b c v
  unfold J
  rw [this]
  exact Submodule.smul_mem _ _ hw

end PaperAudit.C92
