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
