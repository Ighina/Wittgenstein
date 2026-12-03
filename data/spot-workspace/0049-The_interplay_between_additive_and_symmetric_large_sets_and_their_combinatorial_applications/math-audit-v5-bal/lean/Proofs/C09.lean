import Mathlib

/-!
Claim C09 — l. 137.

Verbatim: "the map h : (ℤ, +, ·) → (ℤ, ⊕_t, ⊙_t) defined by h(x) = x + t for all x ∈ ℤ is a ring isomorphism"

Translation: Ring isomorphism rendered as: h bijective and h(x+y) = h x ⊕_t h y, h(xy) = h x ⊙_t h y (that (ℤ,⊕_t,⊙_t) is a ring follows by transport). Deviations: none.
-/

namespace PaperAudit.C09

/-- `a ⊙_{l,k} b = l a b + k(a+b) + (k²−k)/l` (Def. 2.6, l. 128). Integer division is exact
under the standing hypothesis `l ∣ k(k−1)`. -/
def odot (l k a b : ℤ) : ℤ := l * a * b + k * (a + b) + (k ^ 2 - k) / l

/-- `a ⊙_t b = a ⊙_{1,−t} b` (l. 137). -/
def odotT (t a b : ℤ) : ℤ := odot 1 (-t) a b

/-- `a ⊕_t b = a + b − t` (l. 137). -/
def oplusT (t a b : ℤ) : ℤ := a + b - t

def claim : Prop :=
  ∀ t : ℤ, Function.Bijective (fun x : ℤ => x + t) ∧
    ∀ x y : ℤ, (x + y) + t = oplusT t (x + t) (y + t) ∧ (x * y) + t = odotT t (x + t) (y + t)

end PaperAudit.C09

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C09.lean): DO NOT EDIT ====

namespace PaperAudit.C09

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro t
  refine ⟨⟨fun a b h => by simpa using h, fun y => ⟨y - t, by simp⟩⟩, ?_⟩
  intro x y
  refine ⟨by unfold oplusT; ring, ?_⟩
  unfold odotT odot
  simp only [Int.ediv_one]
  ring

end PaperAudit.C09
