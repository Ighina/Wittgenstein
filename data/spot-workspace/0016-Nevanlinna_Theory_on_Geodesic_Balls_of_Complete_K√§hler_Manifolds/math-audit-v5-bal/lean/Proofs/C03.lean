import Mathlib

/-!
Claim C03 — §2, after Remark 2.2, paper line 206.

Verbatim: "In this paper, besides conditions (a) and (b), one assumes that 𝒮 satisfies an
additional condition: L(x) = 0 if and only if x = o. This condition forces L to be a
univalent function."

Translation: S is an arbitrary noncompact Riemann surface (l. 185): a connected, Hausdorff,
noncompact complex 1-manifold `M` (charted on ℂ, holomorphic transition maps =
`IsManifold 𝓘(ℂ) ⊤ M`). A holomorphic form 𝒮 satisfying (b) (all periods vanish, l. 190)
is exactly the differential of a single-valued holomorphic function, namely
`L(x) = ∫_o^x 𝒮` (l. 201); so (a)+(b) are rendered as: `L : M → ℂ` holomorphic
(`MDifferentiable 𝓘(ℂ) 𝓘(ℂ) L`) with nowhere-vanishing differential
(`mfderiv … L x ≠ 0`, i.e. 𝒮 = dL has no zeros). The extra condition is
`∀ x, L x = 0 ↔ x = o`. "Univalent" is `Function.Injective L`.
Version 2: revised after the statement audit (v1 quantified over planar domains only).
Deviations from the paper: none (T2 is part of "Riemann surface").
-/

namespace PaperAudit.C03

open scoped Manifold

def claim : Prop :=
  ∀ (M : Type) [TopologicalSpace M] [T2Space M] [ChartedSpace ℂ M]
    [IsManifold 𝓘(ℂ) ⊤ M] [ConnectedSpace M] [NoncompactSpace M]
    (L : M → ℂ) (o : M),
    MDifferentiable 𝓘(ℂ) 𝓘(ℂ) L →
    (∀ x, mfderiv 𝓘(ℂ) 𝓘(ℂ) L x ≠ 0) →
    (∀ x, L x = 0 ↔ x = o) →
    Function.Injective L

end PaperAudit.C03

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C03.lean): DO NOT EDIT ====

namespace PaperAudit.C03

open TopologicalSpace Topology
open scoped Manifold

theorem key (U : Opens ℂ) (f : ℂ → ℂ) (hf : ∀ z, DifferentiableAt ℂ f z)
    (hf' : ∀ z, deriv f z ≠ 0) (x : U) :
    mfderiv 𝓘(ℂ) 𝓘(ℂ) (f ∘ (Subtype.val : U → ℂ)) x ≠ 0 := by
  have h := ((contMDiff_subtype_val (I := 𝓘(ℂ)) (n := 1) (U := U)).mdifferentiableAt
    one_ne_zero (x := x))
  have hg : MDifferentiableAt 𝓘(ℂ) 𝓘(ℂ) (f ∘ (Subtype.val : U → ℂ)) x :=
    MDifferentiableAt.comp (I' := 𝓘(ℂ)) x ((hf _).mdifferentiableAt) h
  rw [mfderiv]
  simp [hg]
  have e := TopologicalSpace.Opens.chartAt_subtype_val_symm_eventuallyEq (H := ℂ) U (x := x)
  have e2 : f =ᶠ[nhds (chartAt ℂ (x:ℂ) (x:ℂ))] (f ∘ Subtype.val) ∘ (chartAt ℂ x).symm := by
    have := e.fun_comp f
    simpa [chartAt, Function.comp_def] using this
  have e3 : fderiv ℂ f (chartAt ℂ x x) =
      fderiv ℂ ((f ∘ Subtype.val) ∘ ↑(chartAt ℂ x).symm) (chartAt ℂ x x) :=
    e2.fderiv_eq (𝕜 := ℂ)
  intro hz
  have := congrArg (fun T => T (1 : ℂ)) hz
  rw [← e3] at this
  simp [tangentSpaceCastModel] at this
  apply hf' (chartAt ℂ x x)
  exact this

def strip : Opens ℂ :=
  ⟨{z : ℂ | |z.im| < 2 * Real.pi}, by
    have : IsOpen {z : ℂ | |z.im| < 2 * Real.pi} :=
      isOpen_lt (continuous_abs.comp Complex.continuous_im) continuous_const
    exact this⟩

theorem mem_strip (z : ℂ) : z ∈ strip ↔ |z.im| < 2 * Real.pi := Iff.rfl

theorem strip_conn : ConnectedSpace strip := by
  refine isConnected_iff_connectedSpace.mp ?_
  refine ⟨⟨0, by simp [mem_strip, Real.pi_pos]⟩, ?_⟩
  have hconv : Convex ℝ {z : ℂ | |z.im| < 2 * Real.pi} := by
    intro a ha b hb s t hs ht hst
    show |(s • a + t • b).im| < 2 * Real.pi
    simp only [Set.mem_setOf_eq] at ha hb
    simp only [Complex.add_im, Complex.real_smul, Complex.mul_im, Complex.ofReal_re,
      Complex.ofReal_im, zero_mul, add_zero]
    rw [abs_lt] at *
    obtain ⟨h1, h2⟩ := ha
    obtain ⟨h3, h4⟩ := hb
    have ht' : t = 1 - s := by linarith
    subst ht'
    rcases hs.eq_or_lt with h0 | h0
    · subst h0
      constructor <;> simp <;> linarith
    · constructor <;> nlinarith [mul_pos h0 (sub_pos.2 h1), mul_nonneg ht (sub_nonneg.2 h3.le),
        mul_pos h0 (sub_pos.2 h2), mul_nonneg ht (sub_nonneg.2 h4.le)]
  exact hconv.isPreconnected

theorem strip_noncompact : NoncompactSpace strip := by
  refine ⟨fun hc => ?_⟩
  have hcomp : IsCompact (Subtype.val '' (Set.univ : Set strip)) := hc.image continuous_subtype_val
  obtain ⟨R, hR⟩ := hcomp.isBounded.subset_closedBall 0
  have hm : (((|R| + 1 : ℝ)) : ℂ) ∈ strip := by simp [mem_strip, Real.pi_pos]
  have := hR ⟨⟨_, hm⟩, trivial, rfl⟩
  rw [mem_closedBall_zero_iff, Complex.norm_real, Real.norm_of_nonneg (by positivity)] at this
  linarith [le_abs_self R]

theorem strip_zero (z : ℂ) (hz : z ∈ strip) : Complex.exp z - 1 = 0 ↔ z = 0 := by
  rw [sub_eq_zero, Complex.exp_eq_one_iff]
  constructor
  · rintro ⟨n, rfl⟩
    have h : |(n : ℝ)| * (2 * Real.pi) < 2 * Real.pi := by
      have := hz
      rw [mem_strip] at this
      simpa [abs_mul, abs_of_pos Real.pi_pos] using this
    have h1 : |(n : ℝ)| < 1 := by
      by_contra hh
      push Not at hh
      nlinarith [Real.pi_pos]
    have : n = 0 := by
      have h2 : |n| < 1 := by exact_mod_cast h1
      have := abs_lt.mp h2
      omega
    simp [this]
  · rintro rfl; exact ⟨0, by simp⟩

theorem refuted : ¬ claim := by
  intro hcl
  have := strip_conn
  have := strip_noncompact
  have h0 : (0 : ℂ) ∈ strip := by simp [mem_strip, Real.pi_pos]
  have hdiff : ∀ z, DifferentiableAt ℂ (fun z : ℂ => Complex.exp z - 1) z :=
    fun z => (Complex.differentiableAt_exp).sub_const 1
  have hder : ∀ z, deriv (fun z : ℂ => Complex.exp z - 1) z ≠ 0 := by
    intro z
    simp [Complex.exp_ne_zero]
  have hinj := hcl strip (fun z => Complex.exp z - 1) ⟨0, h0⟩
    (by
      have h1 : MDifferentiable 𝓘(ℂ) 𝓘(ℂ) (Subtype.val : strip → ℂ) :=
        (contMDiff_subtype_val (I := 𝓘(ℂ)) (n := 1) (U := strip)).mdifferentiable one_ne_zero
      have h2 : MDifferentiable 𝓘(ℂ) 𝓘(ℂ) (fun z : ℂ => Complex.exp z - 1) :=
        fun z => (hdiff z).mdifferentiableAt
      exact h2.comp h1)
    (fun x => key strip (fun z : ℂ => Complex.exp z - 1) hdiff hder x)
    (fun x => by
      rw [Subtype.ext_iff]
      exact strip_zero x.1 x.2)
  have ha : (Complex.I * (Real.pi / 2 : ℝ)) ∈ strip := by
    simp [mem_strip]
    rw [abs_lt]; constructor <;> linarith [Real.pi_pos]
  have hb : (Complex.I * (Real.pi / 2 : ℝ) - 2 * Real.pi * Complex.I) ∈ strip := by
    simp [mem_strip, abs_of_pos Real.pi_pos]
    rw [abs_lt]; constructor <;> linarith [Real.pi_pos]
  have := @hinj ⟨_, ha⟩ ⟨_, hb⟩ (by
    simp only [sub_left_inj]
    rw [Complex.exp_sub]
    have : Complex.exp (2 * Real.pi * Complex.I) = 1 := by
      rw [Complex.exp_eq_one_iff]; exact ⟨1, by simp⟩
    rw [this, div_one])
  have h := congrArg (fun z : strip => z.1.im) this
  simp at h
  linarith [Real.pi_pos]

end PaperAudit.C03
