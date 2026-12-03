import Mathlib

/-!
Claim C11 — Theorem 3, proof, paper lines 100–104.

Verbatim: "considering a relatively compact symmetric identity neighbourhood V and observing
that the union \( K := \bigcup_{n=1}^{\infty} nV \) is an open σ-compact subgroup."

Translation: V ∈ 𝓝 0, −V = V, closure V compact. nV is the n-fold sumset V + ⋯ + V,
defined below as `sumPow V n` (sumPow V 1 = V). K = ⋃_{n ≥ 1} nV = ⋃ n, sumPow V (n+1).
"K is an open σ-compact subgroup" = there is an additive subgroup with carrier K, and K is
open and σ-compact.
Deviations from the paper: none.
-/

namespace PaperAudit.C11

/-- `sumPow V n` = V + ⋯ + V (n summands), with `sumPow V 0 = {0}`. -/
def sumPow {G : Type} [AddCommGroup G] (V : Set G) : ℕ → Set G
  | 0 => {0}
  | n + 1 => Set.image2 (· + ·) (sumPow V n) V

def claim : Prop :=
  ∀ (G : Type) [AddCommGroup G] [TopologicalSpace G] [IsTopologicalAddGroup G]
    [LocallyCompactSpace G] [T2Space G] (V : Set G),
    V ∈ nhds (0 : G) → (fun x => -x) '' V = V → IsCompact (closure V) →
      (∃ S : AddSubgroup G, (S : Set G) = ⋃ n : ℕ, sumPow V (n + 1)) ∧
      IsOpen (⋃ n : ℕ, sumPow V (n + 1)) ∧ IsSigmaCompact (⋃ n : ℕ, sumPow V (n + 1))

end PaperAudit.C11

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C11.lean): DO NOT EDIT ====

namespace PaperAudit.C11

lemma sp_add {G : Type} [AddCommGroup G] (V : Set G) (m n : ℕ) {x y : G}
    (hx : x ∈ sumPow V m) (hy : y ∈ sumPow V n) : x + y ∈ sumPow V (m + n) := by
  induction n generalizing y with
  | zero => simp [sumPow] at hy; subst hy; simpa using hx
  | succ n ih =>
    obtain ⟨y', hy', s, hs, hrfl⟩ := hy
    subst hrfl
    exact ⟨x + y', ih hy', s, hs, add_assoc _ _ _⟩

lemma sp_neg {G : Type} [AddCommGroup G] (V : Set G) (hV : ∀ s ∈ V, -s ∈ V) (m : ℕ) {x : G}
    (hx : x ∈ sumPow V m) : -x ∈ sumPow V m := by
  induction m generalizing x with
  | zero => simp [sumPow] at hx; subst hx; simp [sumPow]
  | succ m ih =>
    obtain ⟨y', hy', s, hs, hrfl⟩ := hx
    subst hrfl
    show -(y' + s) ∈ _
    rw [neg_add]
    exact ⟨_, ih hy', _, hV s hs, rfl⟩

lemma sp_compact {G : Type} [AddCommGroup G] [TopologicalSpace G] [IsTopologicalAddGroup G]
    (V : Set G) (hV : IsCompact V) (m : ℕ) : IsCompact (sumPow V m) := by
  induction m with
  | zero => simp [sumPow]
  | succ m ih =>
    have h := (ih.prod hV).image (continuous_add (M := G))
    rw [Set.image_prod] at h
    exact h

lemma sp_mono {G : Type} [AddCommGroup G] (V W : Set G) (h : V ⊆ W) (m : ℕ) :
    sumPow V m ⊆ sumPow W m := by
  induction m with
  | zero => exact fun x hx => hx
  | succ m ih =>
    rintro _ ⟨y, hy, s, hs, rfl⟩
    exact ⟨y, ih hy, s, h hs, rfl⟩

theorem proved : claim := by
  intro G _ _ _ _ _ V hV0 hVs hVc
  have hVn : ∀ s ∈ V, -s ∈ V := by
    intro s hs
    rw [← hVs]; exact ⟨s, hs, rfl⟩
  have h0 : (0 : G) ∈ V := mem_of_mem_nhds hV0
  have hV1 : sumPow V 1 = V := by
    ext x; constructor
    · rintro ⟨y, hy, s, hs, rfl⟩
      simp [sumPow] at hy; subst hy; simpa using hs
    · intro hx
      exact ⟨0, rfl, x, hx, by simp⟩
  let S : AddSubgroup G :=
    { carrier := ⋃ n : ℕ, sumPow V (n + 1)
      zero_mem' := Set.mem_iUnion.2 ⟨0, by rw [hV1]; exact h0⟩
      add_mem' := by
        intro a b ha hb
        obtain ⟨m, hm⟩ := Set.mem_iUnion.1 ha
        obtain ⟨n, hn⟩ := Set.mem_iUnion.1 hb
        refine Set.mem_iUnion.2 ⟨m + n + 1, ?_⟩
        have := sp_add V _ _ hm hn
        have e : m + 1 + (n + 1) = m + n + 1 + 1 := by omega
        rwa [e] at this
      neg_mem' := by
        intro a ha
        obtain ⟨m, hm⟩ := Set.mem_iUnion.1 ha
        exact Set.mem_iUnion.2 ⟨m, sp_neg V hVn _ hm⟩ }
  have hSV : V ⊆ (S : Set G) := fun x hx =>
    Set.mem_iUnion.2 ⟨0, by rw [hV1]; exact hx⟩
  have hopen : IsOpen (S : Set G) :=
    AddSubgroup.isOpen_of_mem_nhds S (g := 0) (Filter.mem_of_superset hV0 hSV)
  have hclosed : IsClosed (S : Set G) := AddSubgroup.isClosed_of_isOpen S hopen
  have hcl : closure V ⊆ (S : Set G) := closure_minimal hSV hclosed
  have hEq : (S : Set G) = ⋃ n : ℕ, sumPow (closure V) (n + 1) := by
    apply Set.Subset.antisymm
    · intro x hx
      obtain ⟨n, hn⟩ := Set.mem_iUnion.1 hx
      exact Set.mem_iUnion.2 ⟨n, sp_mono V _ subset_closure _ hn⟩
    · intro x hx
      obtain ⟨n, hn⟩ := Set.mem_iUnion.1 hx
      have : ∀ m, sumPow (closure V) m ⊆ (S : Set G) := by
        intro m
        induction m with
        | zero => rintro x rfl; exact zero_mem S
        | succ m ih =>
          rintro _ ⟨y, hy, s, hs, rfl⟩
          exact add_mem (ih hy) (hcl hs)
      exact this _ hn
  refine ⟨⟨S, rfl⟩, hopen, ?_⟩
  change IsSigmaCompact (S : Set G)
  rw [hEq]
  exact isSigmaCompact_iUnion_of_isCompact _ (fun n => sp_compact _ hVc _)

end PaperAudit.C11
