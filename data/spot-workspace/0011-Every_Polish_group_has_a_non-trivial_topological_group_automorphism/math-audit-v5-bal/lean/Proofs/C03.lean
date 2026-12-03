import Mathlib

/-!
Claim C03 — §2 remark, paper lines 40–41.

Verbatim: "If additionally G admits a Polish group topology, either G is countable, and so κ ≤ ω,
or G has continuum cardinality, in which case κ = 𝔠."

Translation: the cardinality dichotomy for a Polish group: `Countable G ∨ #G = 𝔠`.
(The consequences κ ≤ ω / κ = 𝔠 follow from #(⊕_κ Z₂) = κ for infinite κ and are not encoded.)
Deviations from the paper: `G : Type`; Booleanness is not needed for the dichotomy and is dropped
(this makes the claim more general, not weaker).
-/

namespace PaperAudit.C03

def claim : Prop :=
  ∀ (G : Type) [Group G] [TopologicalSpace G] [IsTopologicalGroup G] [PolishSpace G],
    Countable G ∨ Cardinal.mk G = Cardinal.continuum

end PaperAudit.C03

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C03.lean): DO NOT EDIT ====

namespace PaperAudit.C03

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

open Cardinal in
theorem card_le (G : Type) [TopologicalSpace G] [PolishSpace G] : #G ≤ 𝔠 := by
  let B := TopologicalSpace.countableBasis G
  have hB : B.Countable := TopologicalSpace.countable_countableBasis G
  have hbas := TopologicalSpace.isBasis_countableBasis G
  let f : G → Set B := fun x => {s | x ∈ s.1}
  have hf : Function.Injective f := by
    intro x y hxy
    apply Inseparable.eq
    rw [hbas.inseparable_iff]
    intro s hs
    have := Set.ext_iff.mp hxy ⟨s, hs⟩
    simpa [f] using this
  calc #G ≤ #(Set B) := Cardinal.mk_le_of_injective hf
    _ = 2 ^ #B := Cardinal.mk_set
    _ ≤ 2 ^ ℵ₀ := by
        apply Cardinal.power_le_power_left (by norm_num)
        exact Cardinal.mk_le_aleph0_iff.mpr hB.to_subtype
    _ = 𝔠 := Cardinal.two_power_aleph0

theorem proved : claim := by
  intro G _ _ _ _
  by_cases h : (Set.univ : Set G).Countable
  · left; exact Set.countable_univ_iff.mp h
  · right
    apply le_antisymm (card_le G)
    obtain ⟨f, -, -, hf⟩ :=
      IsClosed.exists_nat_bool_injection_of_not_countable (isClosed_univ (X := G)) h
    have := Cardinal.mk_le_of_injective hf
    simpa using this

end PaperAudit.C03
