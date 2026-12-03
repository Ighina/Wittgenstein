import Mathlib

/-!
Claim C26 — proof of Proposition 3.9, §3, paper lines 173–177.

Verbatim: "By Proposition 2.9 the poset of f−simples is directed. We show that the graph G
underlying the Hasse quiver of this poset is connected. Let F₁ and F₂ be two isomorphism classes
of f−simples. Then by directedness there exists a third isoclass F₃ with F₁ ≤ F₃ and F₂ ≤ F₃.
As all the isoclasses involved correspond to finite-dimensional modules, the poset of objects
smaller than F₃ has finite height, therefore we have finite paths in the Hasse quiver
connecting F₁ and F₂ to F₃. This proves that the graph G is connected."

Translation: the poset of f-simples is a partial order `P`; finite-dimensionality is a strictly
monotone `d : P → ℕ` (dimension; notation.md). Directed: Definition 2.8. The graph underlying
the Hasse quiver is Mathlib's `SimpleGraph.hasse P` (`a ~ b ↔ a ⋖ b ∨ b ⋖ a`).
Deviations from the paper: the dimension function is the paper's "finite-dimensional modules"
(l. 175); the poset is abstracted.
-/

namespace PaperAudit.C26

/-- Definition 2.8 (l. 53). -/
def IsDirectedPoset (P : Type) [PartialOrder P] : Prop :=
  Nonempty P ∧ ∀ s : Finset P, ∃ u : P, ∀ x ∈ s, x ≤ u

def claim : Prop :=
  ∀ (P : Type) [PartialOrder P] (d : P → ℕ), StrictMono d → IsDirectedPoset P →
    (SimpleGraph.hasse P).Connected

end PaperAudit.C26

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C26.lean): DO NOT EDIT ====

namespace PaperAudit.C26

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
theorem reach (P : Type) [PartialOrder P] (d : P → ℕ) (hd : StrictMono d) :
    ∀ n : ℕ, ∀ x z : P, d z - d x = n → x ≤ z → (SimpleGraph.hasse P).Reachable x z := by
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro x z hn hxz
    by_cases he : x = z
    · subst he; exact SimpleGraph.Reachable.refl _
    have hlt : x < z := lt_of_le_of_ne hxz he
    obtain ⟨c, ⟨hxc, hcz⟩, hmin⟩ := (measure d).wf.has_min {c : P | x < c ∧ c ≤ z} ⟨z, hlt, le_rfl⟩
    have hcov : x ⋖ c := by
      refine ⟨hxc, fun e hxe hec => ?_⟩
      exact hmin e ⟨hxe, hec.le.trans hcz⟩ (hd hec)
    have hadj : (SimpleGraph.hasse P).Adj x c := by
      rw [SimpleGraph.hasse_adj]; exact Or.inl hcov
    have h1 := hd hxc
    have h2 := hd.monotone hcz
    have := ih (d z - d c) (by omega) c z rfl hcz
    exact hadj.reachable.trans this

theorem proved : claim := by
  intro P _ d hd hdir
  obtain ⟨hne, hu⟩ := hdir
  classical
  have := hne
  have key : ∀ x y : P, (SimpleGraph.hasse P).Reachable x y := by
    intro x y
    obtain ⟨u, hu'⟩ := hu {x, y}
    have hx := reach P d hd _ x u rfl (hu' x (by simp))
    have hy := reach P d hd _ y u rfl (hu' y (by simp))
    exact hx.trans hy.symm
  exact ⟨key⟩

-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

end PaperAudit.C26
