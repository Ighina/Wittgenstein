import Mathlib

/-!
Claim C14 — Theorem 2 (b), §IV, paper lines 130-132; proof App. B-C l. 389-398.

Verbatim: "Theorem 2. Let \(G\) be a finite simple graph. Then (a) There exists a function \(f\) and a joint pmf \(p_{XY}(x, y)\) s.t. the \(f\)-confusion graph over m-instances is \(G^{\boxtimes m}\). (b) There exists a function \(g\) and a joint pmf \(p_{XY}(x, y)\) s.t. the \(g\)-confusion graph over m-instances is \(G^{\lor m}\)."

Translation: As C13 with the OR power.
Deviations from the paper: V(G) nonempty; alphabets are finite (`Fintype`), which the paper's 'discrete' with a p.m.f. summing to 1 is read as; m-fold products are written on `Fin m → V` rather than as iterated binary products (canonically isomorphic).
-/

namespace PaperAudit.C14

/-- m-fold OR product G^{∨m} on m-sequences (l. 86). -/
def orPow {V : Type} (G : SimpleGraph V) (m : ℕ) : SimpleGraph (Fin m → V) :=
  SimpleGraph.fromRel fun x x' => ∃ i, G.Adj (x i) (x' i)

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
  ∀ (V : Type) [Fintype V] [Nonempty V] (G : SimpleGraph V),
    ∃ (n : ℕ) (Z : Type) (p : V → Fin n → ℝ) (g : V → Fin n → Z),
      IsPMF p ∧ Assumption1 p ∧ ∀ m : ℕ, 1 ≤ m → confusionM p g m = orPow G m

end PaperAudit.C14
