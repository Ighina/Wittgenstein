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
