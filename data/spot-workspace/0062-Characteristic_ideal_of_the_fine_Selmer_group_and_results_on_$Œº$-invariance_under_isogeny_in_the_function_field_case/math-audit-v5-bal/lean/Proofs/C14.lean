import Mathlib

/-!
Claim C14 — Lemma 2.12 ([BL09a, Lemma 4.1]), paper lines 233–237.

Verbatim: "Let G ≅ ℤ_p^d, for some d ≥ 1 and B be a finite p-primary G-module. Then,
|H^1(G, B)| ≤ |B|^d and |H^1(G, B)| ≤ |B|^{d(d-1)/2}."

Translation:
* G = ℤ_p^d, written multiplicatively as `Multiplicative (Fin d → ℤ_[p])` with the product
  topology.
* B a finite abelian group with the discrete topology and an action of G by additive
  automorphisms (`DistribMulAction`) which is continuous (each orbit map g ↦ g • b is
  continuous), and p-primary (every element killed by some p^k).
* H^1(G, B) is continuous group cohomology: the set of continuous 1-cocycles
  f(gh) = f(g) + g • f(h), modulo the relation "f - f' is a coboundary g ↦ g • b - b".
  (Written as a `Quot` so the file contains no proofs; the relation is already an equivalence
  relation, so this is the usual quotient group as a set.)
* |·| is cardinality (`Cardinal.mk`, so no finiteness of H^1 is presupposed).
Deviations from the paper: none.
-/

namespace PaperAudit.C14

/-- Continuous inhomogeneous 1-cocycles G → B. -/
def Z1 (G B : Type) [Group G] [TopologicalSpace G] [AddCommGroup B] [TopologicalSpace B]
    [DistribMulAction G B] : Type :=
  {f : G → B // Continuous f ∧ ∀ g h : G, f (g * h) = f g + g • f h}

/-- Cohomologous cocycles: their difference is a coboundary g ↦ g • b - b. -/
def Cohom (G B : Type) [Group G] [TopologicalSpace G] [AddCommGroup B] [TopologicalSpace B]
    [DistribMulAction G B] (f f' : Z1 G B) : Prop :=
  ∃ b : B, ∀ g : G, f.1 g - f'.1 g = g • b - b

/-- Continuous cohomology H^1(G, B). -/
def H1 (G B : Type) [Group G] [TopologicalSpace G] [AddCommGroup B] [TopologicalSpace B]
    [DistribMulAction G B] : Type :=
  Quot (Cohom G B)

def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime] (d : ℕ), 1 ≤ d →
    ∀ (B : Type) [AddCommGroup B] [Finite B] [TopologicalSpace B] [DiscreteTopology B]
      [DistribMulAction (Multiplicative (Fin d → ℤ_[p])) B],
      (∀ b : B, Continuous fun g : Multiplicative (Fin d → ℤ_[p]) => g • b) →
      (∀ b : B, ∃ k : ℕ, (p ^ k) • b = 0) →
      Cardinal.mk (H1 (Multiplicative (Fin d → ℤ_[p])) B) ≤ Cardinal.mk B ^ d ∧
      Cardinal.mk (H1 (Multiplicative (Fin d → ℤ_[p])) B) ≤ Cardinal.mk B ^ (d * (d - 1) / 2)

end PaperAudit.C14

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C14.lean): DO NOT EDIT ====

namespace PaperAudit.C14

instance triv3 : DistribMulAction (Multiplicative (Fin 1 → ℤ_[3])) (ZMod 3) where
  smul _ b := b
  one_smul _ := rfl
  mul_smul _ _ _ := rfl
  smul_zero _ := rfl
  smul_add _ _ _ := rfl

theorem cont_f : Continuous fun g : Multiplicative (Fin 1 → ℤ_[3]) =>
    PadicInt.toZMod (Multiplicative.toAdd g 0) := by
  have h1 : Continuous fun g : Multiplicative (Fin 1 → ℤ_[3]) => Multiplicative.toAdd g 0 :=
    (continuous_apply 0).comp (continuous_id)
  refine Continuous.comp ?_ h1
  apply IsLocallyConstant.continuous
  rw [IsLocallyConstant.iff_exists_open]
  intro x
  refine ⟨Metric.ball x 1, Metric.isOpen_ball, Metric.mem_ball_self one_pos, ?_⟩
  intro y hy
  have hn : ‖y - x‖ < 1 := by simpa [dist_eq_norm] using hy
  have hm : y - x ∈ IsLocalRing.maximalIdeal ℤ_[3] := by
    rw [IsLocalRing.mem_maximalIdeal]; exact PadicInt.mem_nonunits.mpr hn
  have := (RingHom.mem_ker (f := (PadicInt.toZMod : ℤ_[3] →+* ZMod 3))).mp
    (by rw [PadicInt.ker_toZMod]; exact hm)
  rw [map_sub] at this
  exact sub_eq_zero.mp this

theorem pk3 (b : ZMod 3) : (3 ^ 1 : ℕ) • b = 0 := by
  revert b; decide

theorem refuted : ¬ claim := by
  intro h
  have h' := (h 3 1 le_rfl (ZMod 3) (fun b => continuous_const) (fun b => ⟨1, pk3 b⟩)).2
  let f0 : Z1 (Multiplicative (Fin 1 → ℤ_[3])) (ZMod 3) :=
    ⟨fun _ => 0, continuous_const, by intro g h; simp [triv3]⟩
  let f1 : Z1 (Multiplicative (Fin 1 → ℤ_[3])) (ZMod 3) :=
    ⟨fun g => PadicInt.toZMod (Multiplicative.toAdd g 0), cont_f, by
      intro g h
      show PadicInt.toZMod ((g*h).toAdd 0) = PadicInt.toZMod (g.toAdd 0) + PadicInt.toZMod (h.toAdd 0)
      simp [toAdd_mul]⟩
  let φ : H1 (Multiplicative (Fin 1 → ℤ_[3])) (ZMod 3) → ZMod 3 :=
    Quot.lift (fun f => f.1 (Multiplicative.ofAdd (fun _ => 1))) (by
      intro f f' ⟨b, hb⟩
      have := hb (Multiplicative.ofAdd (fun _ => 1))
      have e : (Multiplicative.ofAdd (fun _ : Fin 1 => (1:ℤ_[3])) • b : ZMod 3) - b = 0 := sub_self _
      rw [e] at this
      exact sub_eq_zero.mp this)
  have hsub : Subsingleton (H1 (Multiplicative (Fin 1 → ℤ_[3])) (ZMod 3)) := by
    apply Cardinal.le_one_iff_subsingleton.mp
    simpa using h'
  have := congrArg φ (hsub.elim (Quot.mk _ f0) (Quot.mk _ f1))
  simp [φ, f0, f1] at this

end PaperAudit.C14
