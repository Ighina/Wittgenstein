import Mathlib

/-!
Claim C08 — Proposition 5 (lower inclusion), §IV, paper line 108.

Verbatim: "Proposition 5. \(G^{\boxtimes m} \subseteq G^{(m)} \subseteq G^{\lor m}\) for \(m \geq 1\)."

Translation: ⊆ (spanning subgraph) is `≤`; G = confusion p f, G^{(m)} = confusionM p f m. Assumption 1 (l. 104, standing) is a hypothesis.
Deviations from the paper: alphabets are finite (`Fintype`), which the paper's 'discrete' with a p.m.f. summing to 1 is read as; m-fold products are written on `Fin m → V` rather than as iterated binary products (canonically isomorphic).
-/

namespace PaperAudit.C08

/-- m-fold strong product G^{⊠m} on m-sequences (l. 76). -/
def strongPow {V : Type} (G : SimpleGraph V) (m : ℕ) : SimpleGraph (Fin m → V) :=
  SimpleGraph.fromRel fun x x' => ∀ i, x i = x' i ∨ G.Adj (x i) (x' i)

/-- f-confusion graph (Definition 1, l. 28). -/
def confusion {X Y Z : Type} (p : X → Y → ℝ) (f : X → Y → Z) : SimpleGraph X :=
  SimpleGraph.fromRel fun x x' => ∃ y, 0 < p x y * p x' y ∧ f x y ≠ f x' y

/-- f-confusion graph over m instances G^{(m)} (l. 30). -/
def confusionM {X Y Z : Type} (p : X → Y → ℝ) (f : X → Y → Z) (m : ℕ) : SimpleGraph (Fin m → X) :=
  SimpleGraph.fromRel fun x x' => ∃ y : Fin m → Y,
    0 < ∏ i, p (x i) (y i) * p (x' i) (y i) ∧ ∃ j, f (x j) (y j) ≠ f (x' j) (y j)

/-- p is a joint p.m.f. on the finite alphabets (l. 5). -/
def IsPMF {X Y : Type} [Fintype X] [Fintype Y] (p : X → Y → ℝ) : Prop :=
  (∀ x y, 0 ≤ p x y) ∧ ∑ x, ∑ y, p x y = 1

/-- Assumption 1 (l. 104). -/
def Assumption1 {X Y : Type} (p : X → Y → ℝ) : Prop := ∀ x, ∃ y, 0 < p x y

def claim : Prop :=
  ∀ (X Y Z : Type) [Fintype X] [Fintype Y] (p : X → Y → ℝ) (f : X → Y → Z),
    IsPMF p → Assumption1 p → ∀ m : ℕ, 1 ≤ m → strongPow (confusion p f) m ≤ confusionM p f m

end PaperAudit.C08
