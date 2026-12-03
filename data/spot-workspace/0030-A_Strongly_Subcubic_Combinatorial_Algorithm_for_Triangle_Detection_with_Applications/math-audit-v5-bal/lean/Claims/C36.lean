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
