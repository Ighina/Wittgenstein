
open MeasureTheory

lemma Ioo'_isOpen (R : EReal) : IsOpen (Ioo' R) := by
  have : Ioo' R = Set.Ioi 0 ∩ (fun r : ℝ => (r : EReal)) ⁻¹' Set.Iio R := by
    ext r; simp [Ioo']
  rw [this]
  exact isOpen_Ioi.inter (isOpen_Iio.preimage continuous_coe_real_ereal)

lemma aem (R : EReal) (γ : ℝ → ℝ)
    (hγ : ∀ ρ : ℝ, (ρ : EReal) < R → IntegrableOn γ (Set.Ioc 0 ρ)) :
    AEMeasurable γ (volume.restrict (Ioo' R)) := by
  let ι := {q : ℚ // (0:ℝ) < q ∧ ((q:ℝ) : EReal) < R}
  have hsub : Ioo' R ⊆ ⋃ q : ι, Set.Ioc (0:ℝ) (q:ℝ) := by
    intro x hx
    obtain ⟨y, hxy, hyR⟩ := EReal.lt_iff_exists_real_btwn.1 hx.2
    have hxy' : x < y := by exact_mod_cast hxy
    obtain ⟨q, hq1, hq2⟩ := exists_rat_btwn hxy'
    have hq0 : (0:ℝ) < q := hx.1.trans hq1
    have hqR : ((q:ℝ) : EReal) < R := by
      refine lt_trans ?_ hyR
      exact_mod_cast hq2
    exact Set.mem_iUnion.2 ⟨⟨q, hq0, hqR⟩, hx.1, hq1.le⟩
  have : AEMeasurable γ (volume.restrict (⋃ q : ι, Set.Ioc (0:ℝ) (q:ℝ))) := by
    rw [aemeasurable_iUnion_iff]
    intro q
    exact (hγ q q.2.2).aemeasurable
  exact this.mono_set hsub

theorem key (R : EReal) (γ h : ℝ → ℝ) (r0 δ : ℝ)
    (hγ : ∀ ρ : ℝ, (ρ : EReal) < R → IntegrableOn γ (Set.Ioc 0 ρ))
    (hd : ContDiffOn ℝ 1 h (Ioo' R)) (hm : MonotoneOn h (Ioo' R))
    (hr0 : r0 ∈ Ioo' R) (hh0 : 0 < h r0) (hδ : 0 < δ) :
    ∃ E ⊆ Ioo' R, (∫⁻ r in E, ENNReal.ofReal (γ r)) < ⊤ ∧
      ∀ r ∈ Ioo' R \ E, deriv h r ≤ h r ^ (1 + δ) * γ r := by
  have hIo : IsOpen (Ioo' R) := Ioo'_isOpen R
  have hIm : MeasurableSet (Ioo' R) := hIo.measurableSet
  set s : Set ℝ := Ioo' R ∩ Set.Ioi r0 with hs
  have hso : IsOpen s := hIo.inter isOpen_Ioi
  have hsm : MeasurableSet s := hso.measurableSet
  obtain ⟨γt, hγt, hae⟩ := aem R γ hγ
  have hnull : (volume.restrict (Ioo' R)) {x | ¬ γ x = γt x} = 0 := ae_iff.1 hae
  obtain ⟨N, hNsub, hNm, hN0⟩ := exists_measurable_superset_of_null hnull
  have hN0' : volume (N ∩ Ioo' R) = 0 := by
    rw [Measure.restrict_apply hNm] at hN0; exact hN0
  set ht : ℝ → ℝ := s.piecewise h (fun _ => 0) with hht
  have hhtm : Measurable ht :=
    ContinuousOn.measurable_piecewise (hd.continuousOn.mono Set.inter_subset_left)
      continuousOn_const hsm
  have hht_eq : ∀ x ∈ s, ht x = h x := fun x hx => Set.piecewise_eq_of_mem _ _ _ hx
  set T : Set ℝ := {x | ht x ^ (1 + δ) * γt x < deriv h x} with hT
  have hTm : MeasurableSet T :=
    measurableSet_lt ((hhtm.pow_const _).mul hγt) (measurable_deriv h)
  refine ⟨Ioo' R ∩ (Set.Iic r0 ∪ N ∪ T), Set.inter_subset_left, ?_, ?_⟩
  · have hsub : Ioo' R ∩ (Set.Iic r0 ∪ N ∪ T) ⊆
        (Set.Ioc 0 r0 ∪ (N ∩ Ioo' R)) ∪ (T ∩ s) := by
      intro x ⟨hxI, hx⟩
      by_cases hle : x ≤ r0
      · exact Or.inl (Or.inl ⟨hxI.1, hle⟩)
      · rcases hx with (hx | hx) | hx
        · exact absurd hx hle
        · exact Or.inl (Or.inr ⟨hx, hxI⟩)
        · exact Or.inr ⟨hx, hxI, not_le.1 hle⟩
    have hA : (∫⁻ r in Set.Ioc 0 r0, ENNReal.ofReal (γ r)) < ⊤ :=
      (hγ r0 hr0.2).lintegral_lt_top
    have hB : (∫⁻ r in N ∩ Ioo' R, ENNReal.ofReal (γ r)) = 0 :=
      setLIntegral_measure_zero _ _ hN0'
    have hC : (∫⁻ r in T ∩ s, ENNReal.ofReal (γ r)) < ⊤ := by
      have hTs : MeasurableSet (T ∩ s) := hTm.inter hsm
      have hle : (volume.restrict (T ∩ s)) ≤ volume.restrict (Ioo' R) :=
        Measure.restrict_mono (Set.inter_subset_right.trans Set.inter_subset_left) le_rfl
      have hae' : γ =ᵐ[volume.restrict (T ∩ s)] γt := hae.filter_mono (ae_mono hle)
      have e1 : (∫⁻ r in T ∩ s, ENNReal.ofReal (γ r)) =
          ∫⁻ r in T ∩ s, ENNReal.ofReal (γt r) :=
        lintegral_congr_ae (hae'.fun_comp ENNReal.ofReal)
      have hder : ∀ x ∈ s, HasDerivWithinAt h (deriv h x) s x := fun x hx =>
        ((hd.differentiableOn le_rfl x hx.1).differentiableAt
          (hIo.mem_nhds hx.1)).hasDerivAt.hasDerivWithinAt
      have hmono : MonotoneOn h s := hm.mono Set.inter_subset_left
      have cov := lintegral_image_eq_lintegral_deriv_mul_of_monotoneOn hsm hder hmono
        (fun y : ℝ => ENNReal.ofReal (y ^ (-(1 + δ))))
      have hfin : (∫⁻ y in h '' s, ENNReal.ofReal (y ^ (-(1 + δ)))) < ⊤ := by
        have hint : IntegrableOn (fun y : ℝ => y ^ (-(1 + δ))) (Set.Ioi (h r0)) :=
          integrableOn_Ioi_rpow_of_lt (by linarith) hh0
        have hint2 : IntegrableOn (fun y : ℝ => y ^ (-(1 + δ))) (Set.Ici (h r0)) :=
          integrableOn_Ici_iff_integrableOn_Ioi.2 hint
        refine lt_of_le_of_lt (lintegral_mono_set ?_) hint2.lintegral_lt_top
        rintro _ ⟨x, hx, rfl⟩
        exact hm hr0 hx.1 hx.2.le
      have e2 : (∫⁻ x in s, ENNReal.ofReal (deriv h x) *
          ENNReal.ofReal (h x ^ (-(1 + δ)))) < ⊤ := by
        rw [← cov]; exact hfin
      have e3 : (∫⁻ r in T ∩ s, ENNReal.ofReal (γt r)) ≤
          ∫⁻ x in T ∩ s, ENNReal.ofReal (deriv h x) * ENNReal.ofReal (h x ^ (-(1 + δ))) := by
        refine setLIntegral_mono' hTs ?_
        intro x hx
        have hxs : x ∈ s := hx.2
        have hhx : 0 < h x := lt_of_lt_of_le hh0 (hm hr0 hxs.1 hxs.2.le)
        have hTx : ht x ^ (1 + δ) * γt x < deriv h x := hx.1
        rw [hht_eq x hxs] at hTx
        by_cases hg : γt x ≤ 0
        · rw [ENNReal.ofReal_of_nonpos hg]; exact zero_le _
        · push_neg at hg
          have hp : 0 < h x ^ (1 + δ) := Real.rpow_pos_of_pos hhx _
          have hd0 : 0 ≤ deriv h x := by nlinarith [mul_pos hp hg]
          rw [← ENNReal.ofReal_mul hd0]
          apply ENNReal.ofReal_le_ofReal
          rw [Real.rpow_neg hhx.le, ← div_eq_mul_inv, le_div_iff₀ hp]
          nlinarith
      have e4 : (∫⁻ x in T ∩ s, ENNReal.ofReal (deriv h x) *
          ENNReal.ofReal (h x ^ (-(1 + δ)))) ≤
          ∫⁻ x in s, ENNReal.ofReal (deriv h x) * ENNReal.ofReal (h x ^ (-(1 + δ))) :=
        lintegral_mono_set Set.inter_subset_right
      rw [e1]
      exact lt_of_le_of_lt (e3.trans e4) e2
    calc (∫⁻ r in Ioo' R ∩ (Set.Iic r0 ∪ N ∪ T), ENNReal.ofReal (γ r))
        ≤ ∫⁻ r in (Set.Ioc 0 r0 ∪ (N ∩ Ioo' R)) ∪ (T ∩ s), ENNReal.ofReal (γ r) :=
          lintegral_mono_set hsub
      _ ≤ (∫⁻ r in Set.Ioc 0 r0 ∪ (N ∩ Ioo' R), ENNReal.ofReal (γ r)) +
          ∫⁻ r in T ∩ s, ENNReal.ofReal (γ r) := lintegral_union_le _ _ _
      _ ≤ ((∫⁻ r in Set.Ioc 0 r0, ENNReal.ofReal (γ r)) +
          ∫⁻ r in N ∩ Ioo' R, ENNReal.ofReal (γ r)) +
          ∫⁻ r in T ∩ s, ENNReal.ofReal (γ r) := by
          gcongr; exact lintegral_union_le _ _ _
      _ < ⊤ := by
          rw [hB, add_zero]
          exact ENNReal.add_lt_top.2 ⟨hA, hC⟩
  · intro r ⟨hrI, hrE⟩
    have h1 : ¬ (r ≤ r0 ∨ r ∈ N ∨ r ∈ T) := fun h' => hrE ⟨hrI, by
      rcases h' with h' | h' | h'
      · exact Or.inl (Or.inl h')
      · exact Or.inl (Or.inr h')
      · exact Or.inr h'⟩
    push_neg at h1
    obtain ⟨h1a, h1b, h1c⟩ := h1
    have hrs : r ∈ s := ⟨hrI, h1a⟩
    have hγeq : γ r = γt r := by
      by_contra hne
      exact h1b (hNsub hne)
    have hT' : ¬ (ht r ^ (1 + δ) * γt r < deriv h r) := h1c
    rw [hht_eq r hrs] at hT'
    rw [hγeq]
    exact not_lt.1 hT'

theorem proved : claim := by
  refine ⟨?_, ?_⟩
  · intro R γ h r0 δ _ hγ _ hd hm _ hr0 hh0 hδ
    exact key R γ h r0 δ hγ hd hm hr0 hh0 hδ
  · intro h r0 δ hd hm _ hr0 hh0 hδ
    have hI : Ioo' ⊤ = Set.Ioi (0:ℝ) := by
      ext r; simp [Ioo']
    have := key ⊤ (fun _ => 1) h r0 δ
      (fun ρ _ => by simp [integrableOn_const])
      (by rw [hI]; exact hd) (by rw [hI]; exact hm) (by rw [hI]; exact hr0) hh0 hδ
    rw [hI] at this
    sorry
