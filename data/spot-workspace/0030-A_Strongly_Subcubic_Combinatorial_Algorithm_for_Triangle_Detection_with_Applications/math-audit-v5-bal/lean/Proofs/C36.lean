import Mathlib

/-!
Claim C36 — Max-Cut weight identity, paper line 196.

Verbatim: "This edge receives a weight w(X_i, X_j) that equals the number of edges in G between
X_i and V_i \ X_i plus the number of edges between X_i and V_j \ X_j plus the number of edges
between X_j and V_i \ X_i. As a result, the cut X_0 ∪ X_1 ∪ X_2 cuts exactly
w(X_0, X_1) + w(X_1, X_2) + w(X_2, X_0) edges in G."

Translation: `cross G A B` = number of edges of G with one endpoint in A and the other in B.
V₀, V₁, V₂ partition the finite vertex set (l. 194); X_i ⊆ V_i. "Cuts" = edges between
X = X₀ ∪ X₁ ∪ X₂ and V \ X.
Deviations from the paper: none.
-/

namespace PaperAudit.C36

open Classical in
/-- Number of edges of `G` with one endpoint in `A` and the other in `B`. -/
noncomputable def cross {V : Type} [Fintype V] (G : SimpleGraph V) (A B : Finset V) : ℕ :=
  (G.edgeFinset.filter (fun e => ∃ u ∈ A, ∃ v ∈ B, e = s(u, v))).card

/-- The paper's weight w(X_i, X_j) (l. 196). -/
noncomputable def w {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V)
    (Vi Vj Xi Xj : Finset V) : ℕ :=
  cross G Xi (Vi \ Xi) + cross G Xi (Vj \ Xj) + cross G Xj (Vi \ Xi)

def claim : Prop :=
  ∀ (V : Type) [Fintype V] [DecidableEq V] (G : SimpleGraph V)
    (V₀ V₁ V₂ X₀ X₁ X₂ : Finset V),
    Disjoint V₀ V₁ → Disjoint V₁ V₂ → Disjoint V₀ V₂ → V₀ ∪ V₁ ∪ V₂ = Finset.univ →
    X₀ ⊆ V₀ → X₁ ⊆ V₁ → X₂ ⊆ V₂ →
    cross G (X₀ ∪ X₁ ∪ X₂) (Finset.univ \ (X₀ ∪ X₁ ∪ X₂)) =
      w G V₀ V₁ X₀ X₁ + w G V₁ V₂ X₁ X₂ + w G V₂ V₀ X₂ X₀

end PaperAudit.C36

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C36.lean): DO NOT EDIT ====

namespace PaperAudit.C36

open Classical in
theorem cross_eq {V : Type} [Fintype V] (G : SimpleGraph V) (A B : Finset V) :
    cross G A B = ∑ e ∈ G.edgeFinset, if (∃ u ∈ A, ∃ v ∈ B, e = s(u, v)) then 1 else 0 := by
  unfold cross
  rw [Finset.card_filter]

theorem ex_iff {V : Type} (A B : Finset V) (a b : V) :
    (∃ u ∈ A, ∃ v ∈ B, s(a, b) = s(u, v)) ↔ (a ∈ A ∧ b ∈ B) ∨ (b ∈ A ∧ a ∈ B) := by
  constructor
  · rintro ⟨u, hu, v, hv, h⟩
    rw [Sym2.eq_iff] at h
    rcases h with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
    · exact Or.inl ⟨hu, hv⟩
    · exact Or.inr ⟨hu, hv⟩
  · rintro (⟨h1, h2⟩ | ⟨h1, h2⟩)
    · exact ⟨a, h1, b, h2, rfl⟩
    · exact ⟨b, h1, a, h2, Sym2.eq_swap⟩

set_option maxHeartbeats 4000000 in
open Classical in
theorem proved : claim := by
  intro V _ _ G V₀ V₁ V₂ X₀ X₁ X₂ d01 d12 d02 cov h0 h1 h2
  have hcls : ∀ x : V, (x ∈ V₀ ∧ x ∉ V₁ ∧ x ∉ V₂) ∨ (x ∈ V₁ ∧ x ∉ V₀ ∧ x ∉ V₂) ∨
      (x ∈ V₂ ∧ x ∉ V₀ ∧ x ∉ V₁) := by
    intro x
    have hx : x ∈ V₀ ∪ V₁ ∪ V₂ := by rw [cov]; exact Finset.mem_univ x
    simp only [Finset.mem_union] at hx
    have e01 : x ∈ V₀ → x ∉ V₁ := fun h => Finset.disjoint_left.mp d01 h
    have e12 : x ∈ V₁ → x ∉ V₂ := fun h => Finset.disjoint_left.mp d12 h
    have e02 : x ∈ V₀ → x ∉ V₂ := fun h => Finset.disjoint_left.mp d02 h
    tauto
  unfold w
  simp only [cross_eq, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro e _
  induction e using Sym2.ind with
  | _ a b =>
  simp only [ex_iff]
  simp only [Finset.mem_sdiff, Finset.mem_union, Finset.mem_univ, true_and]
  have ha0 : a ∈ X₀ → a ∈ V₀ := fun h => h0 h
  have ha1 : a ∈ X₁ → a ∈ V₁ := fun h => h1 h
  have ha2 : a ∈ X₂ → a ∈ V₂ := fun h => h2 h
  have hb0 : b ∈ X₀ → b ∈ V₀ := fun h => h0 h
  have hb1 : b ∈ X₁ → b ∈ V₁ := fun h => h1 h
  have hb2 : b ∈ X₂ → b ∈ V₂ := fun h => h2 h
  have ca := hcls a
  have cb := hcls b
  by_cases a0 : a ∈ X₀ <;> by_cases a1 : a ∈ X₁ <;> by_cases a2 : a ∈ X₂ <;>
  by_cases b0 : b ∈ X₀ <;> by_cases b1 : b ∈ X₁ <;> by_cases b2 : b ∈ X₂ <;>
  simp_all <;>
  (rcases hcls a with ⟨p, q, r⟩ | ⟨p, q, r⟩ | ⟨p, q, r⟩ <;>
   rcases hcls b with ⟨p', q', r'⟩ | ⟨p', q', r'⟩ | ⟨p', q', r'⟩ <;> simp_all)


end PaperAudit.C36
