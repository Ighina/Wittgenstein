import Mathlib

/-!
Claim C23 — Theorem 2.2.7, proof step, §2.2.5, paper lines 282–286.

Verbatim: "The image of T_ℚ(X) under the Hodge projection coincides with the image of H²(X,ℚ).
Indeed, the kernel of p: H²(X,ℚ) → H^{0,2}(X) is NS_ℚ(X). Therefore,
p(H²(X,ℚ)) = p(T_ℚ(X)) ⊂ p(W_ℚ)".  (T_ℚ(X) := NS_ℚ(X)^⊥, l. 280.)

Translation: V = H²(X,ℚ) (finite-dimensional ℚ-space) with the BBF form `B` (symmetric,
non-degenerate, Thm 2.1.2); N = NS_ℚ(X); W = H^{0,2}(X) viewed as a ℚ-module; p a ℚ-linear map
with ker p = N (the paper's stated justification). T_ℚ = `B.orthogonal N`. The paper's
domain always has η ∈ NS_ℚ with q(η) = 0, η ≠ 0 (pullback of an ample class of B, l. 260,
used in 4.3.5 / 4.8.3), so these are included as hypotheses.
Claim: p(V) = p(T_ℚ).
Deviations from the paper: W is an abstract ℚ-module (the paper's is ℂ); the hypotheses on η
are facts the paper uses elsewhere (l. 260, 461), added to stay inside its domain.
-/

namespace PaperAudit.C23

def claim : Prop :=
  ∀ (V W : Type) [AddCommGroup V] [Module ℚ V] [FiniteDimensional ℚ V]
    [AddCommGroup W] [Module ℚ W]
    (B : LinearMap.BilinForm ℚ V), B.IsSymm → B.Nondegenerate →
    ∀ (N : Submodule ℚ V) (η : V), η ∈ N → η ≠ 0 → B η η = 0 →
    ∀ (p : V →ₗ[ℚ] W), LinearMap.ker p = N →
      LinearMap.range p = (B.orthogonal N).map p

end PaperAudit.C23

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C23.lean): DO NOT EDIT ====

namespace PaperAudit.C23

theorem refuted : ¬ claim := by
  intro h
  let B : LinearMap.BilinForm ℚ (Fin 2 → ℚ) :=
    LinearMap.mk₂ ℚ (fun x y => x 0 * y 1 + x 1 * y 0)
      (by intros; simp; ring) (by intros; simp; ring) (by intros; simp; ring) (by intros; simp; ring)
  have hB : ∀ x y, B x y = x 0 * y 1 + x 1 * y 0 := fun x y => rfl
  have hsymm : B.IsSymm := by
    constructor
    intro x y
    simp [hB]; ring
  have hnd : B.Nondegenerate := by
    constructor
    · intro x hx
      have h0 := hx (Pi.single 1 1)
      have h1 := hx (Pi.single 0 1)
      simp [hB] at h0 h1
      ext i; fin_cases i <;> simp [h0, h1]
    · intro x hx
      have h0 := hx (Pi.single 1 1)
      have h1 := hx (Pi.single 0 1)
      simp [hB] at h0 h1
      ext i; fin_cases i <;> simp [h0, h1]
  let p : (Fin 2 → ℚ) →ₗ[ℚ] ℚ := LinearMap.proj 1
  have key := h (Fin 2 → ℚ) ℚ B hsymm hnd (LinearMap.ker p) (Pi.single 0 1)
    (by simp [p]) (by simp) (by simp [hB]) p rfl
  have : (1 : ℚ) ∈ LinearMap.range p := ⟨Pi.single 1 1, by simp [p]⟩
  rw [key] at this
  obtain ⟨y, hy, hy1⟩ := this
  have := hy (Pi.single 0 1) (by simp [p])
  simp [hB] at this
  simp [p] at hy1
  rw [hy1] at this; exact one_ne_zero this

end PaperAudit.C23
