import Mathlib

/-!
Claim C23 — proof of Theorem 3.3 (1), §3, paper line 124.

Verbatim: "Indeed if s, t are real with s² + t² = 1 then (sI + tJ)* = sI + tL_i is an isometric
isomorphism, so sI + tJ is isometric. We remark that sI + tJ is clearly seen to have inverse
sI - tJ."

Translation: X a real normed space, `J : X →L[ℝ] X` with `J ∘ J = −id`, `s t : ℝ` with
`s² + t² = 1`; then `sI − tJ` is a two-sided inverse of `sI + tJ`.
Deviations from the paper: the hypothesis `J² = −I` is the complex-structure criterion under
which this remark is made (l. 49: "if and only if J² = −I and x ↦ sx + tJ(x) is an isometry",
and J is the predual of L_i with L_i² = −I). Line 124 itself also prints "J² = I"; that sign is
claim C22, audited separately.
-/

namespace PaperAudit.C23

def claim : Prop :=
  ∀ (X : Type) [NormedAddCommGroup X] [NormedSpace ℝ X] (J : X →L[ℝ] X) (s t : ℝ),
    J.comp J = -ContinuousLinearMap.id ℝ X → s ^ 2 + t ^ 2 = 1 →
    (s • ContinuousLinearMap.id ℝ X + t • J).comp (s • ContinuousLinearMap.id ℝ X - t • J)
        = ContinuousLinearMap.id ℝ X ∧
    (s • ContinuousLinearMap.id ℝ X - t • J).comp (s • ContinuousLinearMap.id ℝ X + t • J)
        = ContinuousLinearMap.id ℝ X

end PaperAudit.C23

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C23.lean): DO NOT EDIT ====

namespace PaperAudit.C23

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
theorem proved : claim := by
  intro X _ _ J s t hJ hst
  have e1 : ∀ x, J (J x) = -x := fun x => by
    have := congrArg (fun T => T x) hJ
    simpa using this
  have hx : ∀ x : X, (s ^ 2 + t ^ 2) • x = x := fun x => by rw [hst, one_smul]
  constructor <;> (ext x; simp [e1]; refine Eq.trans ?_ (hx x); module)

end PaperAudit.C23
