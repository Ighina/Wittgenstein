import Mathlib

/-!
Claim C09 — Lemma 2.3, §2, paper lines 67–70.

Verbatim: "Let (G, +, τ) be a Boolean Hausdorff topological group. For every finite collection
{xi}i<n ⊆ G of Z₂-linearly independent elements, there exists an identity neighbourhood U such that
(1) for every two distinct elements x, x′ ∈ L := span{xi}i<n, (x + U) ∩ (x′ + U) = ∅; and
(2) FL := G \ (L + U) has empty interior."

Translation: Boolean group with its Z₂-structure = `[AddCommGroup G] [Module (ZMod 2) G]`;
the family is `x : Fin n → G`, independence `LinearIndependent (ZMod 2) x`;
L = `Submodule.span (ZMod 2) (Set.range x)`; translate `a + U` = `(a + ·) '' U`;
`L + U` is the pointwise sum of sets. "identity neighbourhood" = open set containing 0, as in the
proof (𝒫 ⊆ τ, l. 74).
Deviations from the paper: `G : Type`; identity neighbourhood read as open (l. 74).
-/

namespace PaperAudit.C09

open scoped Pointwise

def claim : Prop :=
  ∀ (G : Type) [AddCommGroup G] [Module (ZMod 2) G] [TopologicalSpace G]
    [IsTopologicalAddGroup G] [T2Space G] (n : ℕ) (x : Fin n → G),
    LinearIndependent (ZMod 2) x →
    ∃ U : Set G, IsOpen U ∧ (0 : G) ∈ U ∧
      (∀ a ∈ Submodule.span (ZMod 2) (Set.range x), ∀ b ∈ Submodule.span (ZMod 2) (Set.range x),
        a ≠ b → Disjoint ((a + ·) '' U) ((b + ·) '' U)) ∧
      interior (((Submodule.span (ZMod 2) (Set.range x) : Set G) + U)ᶜ) = ∅

end PaperAudit.C09

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C09.lean): DO NOT EDIT ====

namespace PaperAudit.C09

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

open scoped Pointwise

theorem key {G : Type} [AddCommGroup G] [TopologicalSpace G] [IsTopologicalAddGroup G]
    [T2Space G] (L : Set G) (hLf : L.Finite) (h0 : (0 : G) ∈ L)
    (hadd : ∀ a ∈ L, ∀ b ∈ L, a + b ∈ L) (hself : ∀ x : G, x + x = 0) :
    ∃ U : Set G, IsOpen U ∧ (0 : G) ∈ U ∧
      (∀ a ∈ L, ∀ b ∈ L, a ≠ b → ∀ u ∈ U, ∀ v ∈ U, a + u ≠ b + v) ∧
      interior ((L + U)ᶜ) = ∅ := by
  have hinv : ∀ a b : G, a + (a + b) = b := fun a b => by
    rw [← add_assoc, hself, zero_add]
  haveI : Finite L := hLf.to_subtype
  let P : Set (Set G) := {U | IsOpen U ∧ (0 : G) ∈ U ∧
      ∀ a ∈ L, ∀ b ∈ L, a ≠ b → ∀ u ∈ U, ∀ v ∈ U, a + u ≠ b + v}
  -- nonempty
  obtain ⟨Ux, hUx, hUxd⟩ := hLf.t2_separation
  have hU0 : (⋂ x ∈ L, ((fun w => x + w) ⁻¹' Ux x)) ∈ P := by
    refine ⟨?_, ?_, ?_⟩
    · exact hLf.isOpen_biInter (fun x _ => (hUx x).2.preimage (continuous_const.add continuous_id))
    · simp only [Set.mem_iInter, Set.mem_preimage]
      intro x _; simpa using (hUx x).1
    · intro a ha b hb hab u hu v hv h
      simp only [Set.mem_iInter, Set.mem_preimage] at hu hv
      have h1 := hu a ha
      have h2 := hv b hb
      rw [h] at h1
      exact Set.disjoint_left.mp (hUxd ha hb hab) h1 h2
  obtain ⟨U, -, hmax⟩ := zorn_subset_nonempty P (by
    intro c hcP hc hne
    refine ⟨⋃₀ c, ⟨?_, ?_, ?_⟩, fun s hs => Set.subset_sUnion_of_mem hs⟩
    · exact isOpen_sUnion (fun s hs => (hcP hs).1)
    · obtain ⟨s, hs⟩ := hne
      exact ⟨s, hs, (hcP hs).2.1⟩
    · intro a ha b hb hab u hu v hv h
      obtain ⟨s, hs, hus⟩ := hu
      obtain ⟨s', hs', hvs⟩ := hv
      rcases hc.total hs hs' with hss | hss
      · exact (hcP hs').2.2 a ha b hb hab u (hss hus) v hvs h
      · exact (hcP hs).2.2 a ha b hb hab u hus v (hss hvs) h) _ hU0
  obtain ⟨hUo, hU0m, hUd⟩ := hmax.prop
  refine ⟨U, hUo, hU0m, hUd, ?_⟩
  by_contra hne
  set V := interior ((L + U)ᶜ) with hV
  have hVne : V.Nonempty := Set.nonempty_iff_ne_empty.mpr hne
  have hVo : IsOpen V := isOpen_interior
  have hVF : V ⊆ (L + U)ᶜ := interior_subset
  -- closure under translation
  have hVtr : ∀ x ∈ L, ∀ v ∈ V, x + v ∈ V := by
    intro x hx v hv
    have hT : ((fun w => x + w) ⁻¹' V) ⊆ (L + U)ᶜ := by
      intro w hw hwm
      obtain ⟨l, hl, u, hu, rfl⟩ := hwm
      apply hVF hw
      refine Set.mem_add.mpr ⟨x + l, hadd x hx l hl, u, hu, ?_⟩
      abel
    have hTo : IsOpen ((fun w => x + w) ⁻¹' V) := hVo.preimage (continuous_const.add continuous_id)
    have := interior_maximal hT hTo
    have hm : x + v ∈ (fun w => x + w) ⁻¹' V := by
      show x + (x + v) ∈ V
      rw [hinv]; exact hv
    exact this hm
  obtain ⟨v, hv⟩ := hVne
  obtain ⟨Wx, hWx, hWxd⟩ := (hLf.image (fun x => v + x)).t2_separation
  let V' : Set G := ⋂ x ∈ L, ((fun w => x + w) ⁻¹' (V ∩ Wx (v + x)))
  have hV'o : IsOpen V' :=
    hLf.isOpen_biInter (fun x _ => (hVo.inter (hWx _).2).preimage
      (continuous_const.add continuous_id))
  have hvV' : v ∈ V' := by
    simp only [V', Set.mem_iInter, Set.mem_preimage]
    intro x hx
    exact ⟨hVtr x hx v hv, by rw [add_comm x v]; exact (hWx (v + x)).1⟩
  have hV'V : V' ⊆ V := by
    intro w hw
    simp only [V', Set.mem_iInter, Set.mem_preimage] at hw
    have := (hw 0 h0).1
    simpa using this
  have hW : U ∪ V' ∈ P := by
    refine ⟨hUo.union hV'o, Or.inl hU0m, ?_⟩
    intro a ha b hb hab p hp q hq h
    have hUV : ∀ a ∈ L, ∀ p ∈ U, ∀ q ∈ V', ∀ b ∈ L, a + p ≠ b + q := by
      intro a ha p hp q hq b hb h
      apply hVF (hVtr b hb q (hV'V hq))
      rw [← h]
      exact Set.mem_add.mpr ⟨a, ha, p, hp, rfl⟩
    rcases hp with hp | hp <;> rcases hq with hq | hq
    · exact hUd a ha b hb hab p hp q hq h
    · exact hUV a ha p hp q hq b hb h
    · exact hUV b hb q hq p hp a ha h.symm
    · simp only [V', Set.mem_iInter, Set.mem_preimage] at hp hq
      have h1 := (hp a ha).2
      have h2 := (hq b hb).2
      rw [h] at h1
      refine Set.disjoint_left.mp (hWxd (Set.mem_image_of_mem _ ha)
        (Set.mem_image_of_mem _ hb) ?_) h1 h2
      intro hh; exact hab (add_left_cancel hh)
  have hsub : V' ⊆ U := fun w hw =>
    (hmax.le_of_ge hW Set.subset_union_left) (Or.inr hw)
  apply hVF (hV'V hvV')
  exact Set.mem_add.mpr ⟨0, h0, v, hsub hvV', zero_add v⟩

theorem proved : claim := by
  intro G _ _ _ _ _ n x _
  have hself : ∀ y : G, y + y = 0 := by
    intro y
    rw [← two_smul (ZMod 2) y]
    have : (2 : ZMod 2) = 0 := by decide
    rw [this, zero_smul]
  haveI : Module.Finite (ZMod 2) (Submodule.span (ZMod 2) (Set.range x)) :=
    FiniteDimensional.span_of_finite _ (Set.finite_range x)
  haveI : Finite (Submodule.span (ZMod 2) (Set.range x)) := Module.finite_of_finite (ZMod 2)
  obtain ⟨U, hUo, hU0, hUd, hUi⟩ := key (Submodule.span (ZMod 2) (Set.range x) : Set G)
    (Set.toFinite _) (Submodule.zero_mem _) (fun a ha b hb => Submodule.add_mem _ ha hb) hself
  refine ⟨U, hUo, hU0, ?_, hUi⟩
  intro a ha b hb hab
  rw [Set.disjoint_left]
  rintro _ ⟨u, hu, rfl⟩ ⟨v, hv, h⟩
  exact hUd a ha b hb hab u hu v hv h.symm

end PaperAudit.C09
