import Mathlib

/-!
Claim C40 — proof of Theorem 5.1, paper line 647.

Verbatim: "Also note that A is finite. Therefore, χ(Γ, E_1[p^∞](K_∞)) = χ(Γ, E_2[p^∞](K_∞)) =
χ(Γ, H^0_fl(K_∞, A)) = 1."

Translation: for Γ ≅ ℤ_p with topological generator γ acting on a finite (discrete) module M,
H^0(Γ, M) = ker(γ − 1), H^1(Γ, M) = coker(γ − 1), H^i = 0 for i ≥ 2, so
χ(Γ, M) = #ker(γ − 1) / #coker(γ − 1). The claim is that this equals 1 for every finite M and
every automorphism γ.
Deviations from the paper: cohomology of procyclic Γ rendered via γ − 1 (standard).
-/

namespace PaperAudit.C40

def claim : Prop :=
  ∀ (M : Type) [AddCommGroup M] [Finite M] (γ : M ≃+ M),
    ((Nat.card (γ.toAddMonoidHom - AddMonoidHom.id M).ker : ℚ) /
      (Nat.card (M ⧸ (γ.toAddMonoidHom - AddMonoidHom.id M).range) : ℚ)) = 1

end PaperAudit.C40

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C40.lean): DO NOT EDIT ====

namespace PaperAudit.C40

theorem proved : claim := by
  intro M _ _ γ
  set f : M →+ M := γ.toAddMonoidHom - AddMonoidHom.id M
  have h1 := AddSubgroup.card_eq_card_quotient_mul_card_addSubgroup f.range
  have h2 := AddSubgroup.card_eq_card_quotient_mul_card_addSubgroup f.ker
  have h3 : Nat.card (M ⧸ f.ker) = Nat.card f.range :=
    Nat.card_congr (QuotientAddGroup.quotientKerEquivRange f).toEquiv
  have hpos : 0 < Nat.card f.range := Nat.card_pos
  have hpos2 : 0 < Nat.card f.ker := Nat.card_pos
  have : Nat.card f.ker = Nat.card (M ⧸ f.range) := by
    rw [h3] at h2
    have : Nat.card f.range * Nat.card f.ker = Nat.card f.range * Nat.card (M ⧸ f.range) := by
      rw [← h2, h1, mul_comm]
    exact Nat.eq_of_mul_eq_mul_left hpos this
  have hq : (0 : ℚ) < Nat.card (M ⧸ f.range) := by exact_mod_cast Nat.card_pos
  rw [this]
  exact div_self hq.ne'

end PaperAudit.C40
