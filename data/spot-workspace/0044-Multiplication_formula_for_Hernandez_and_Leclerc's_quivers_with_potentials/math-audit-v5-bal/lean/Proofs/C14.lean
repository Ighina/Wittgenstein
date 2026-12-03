import Mathlib

/-!
Claim C14 — Lemma 3.1, first part, (3.7), §3.2, paper lines 292–296 (setup l. 255–290).

Verbatim: "Given a pair of vector spaces \((T', W')\), for an element \(z \in \mathrm{Hom}_I(T', W/W')\)
we have \(V_z \in \mathrm{Gr}_\beta(m(\eta))\) if and only if
x_{2,h} z(t) - z x_{1,h}(t) + u_h(t) \in W' \quad \text{for all } t \in T' \tag{3.7}"
with (3.4) "x_h = \begin{pmatrix} x_{2,h} & u_h \\ 0 & x_{1,h} \end{pmatrix}" and
"V_z = (W', 0) + \{ (z(t), t) \mid t \in T' \}".

Translation: V = W ⊕ T is `W × T`; one arrow h acts by x(w,t) = (x2 w + u t, x1 t)
(the condition for all arrows is the conjunction of the conditions for each h, so one arrow
suffices). V_z ∈ Gr_β(m(η)) means V_z is stable under x (dimension β is automatic).
z is taken as a linear map T' → W (a lift of the paper's z: T' → W/W'; the formula
x_{2,h} z(t) needs a vector of W, and both V_z and (3.7) depend only on z mod W').
(T', W') is a point of the target of q_η (l. 290, 266), i.e. W' ≤ W is x2-stable (a submodule
of M2) and T' ≤ T is x1-stable (a submodule of M1).
Deviations from the paper: the x1- and x2-stability of T', W' is made explicit (implicit at l. 266/290,
where (T',W') ∈ Gr_{α1}(M1) × Gr_{α2}(M2)).
-/

namespace PaperAudit.C14

/-- `V_z = (W',0) + {(z t, t) | t ∈ T'}` as a subset of `W × T`. -/
def Vz {K W T : Type} [Field K] [AddCommGroup W] [Module K W] [AddCommGroup T] [Module K T]
    (W' : Submodule K W) (T' : Submodule K T) (z : T' →ₗ[K] W) : Set (W × T) :=
  {v | ∃ w ∈ W', ∃ t : T', v = (w + z t, (t : T))}

def claim : Prop :=
  ∀ (K : Type) [Field K] (W T : Type) [AddCommGroup W] [Module K W]
    [AddCommGroup T] [Module K T]
    (x2 : W →ₗ[K] W) (x1 : T →ₗ[K] T) (u : T →ₗ[K] W)
    (W' : Submodule K W) (T' : Submodule K T)
    (_hW' : ∀ w ∈ W', x2 w ∈ W') (hT' : ∀ t ∈ T', x1 t ∈ T')
    (z : T' →ₗ[K] W),
    (∀ v ∈ Vz W' T' z, (x2 v.1 + u v.2, x1 v.2) ∈ Vz W' T' z) ↔
      ∀ t : T', x2 (z t) - z ⟨x1 t, hT' t t.2⟩ + u t ∈ W'

end PaperAudit.C14

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C14.lean): DO NOT EDIT ====

namespace PaperAudit.C14

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro K _ W T _ _ _ _ x2 x1 u W' T' hW' hT' z
  constructor
  · intro h t
    obtain ⟨w, hw, t', ht'⟩ := h (z t + 0, (t : T)) ⟨0, W'.zero_mem, t, by simp⟩
    have h2 : (t' : T) = x1 t := (congrArg Prod.snd ht').symm
    have h1 := congrArg Prod.fst ht'
    have e : t' = ⟨x1 t, hT' t t.2⟩ := Subtype.ext h2
    subst e
    simp only at h1
    have : x2 (z t) - z ⟨x1 t, hT' t t.2⟩ + u t = w := by
      simp at h1
      rw [eq_comm, ← sub_eq_zero] at h1 ⊢
      rw [← h1]; abel
    rw [this]; exact hw
  · intro h v hv
    obtain ⟨w, hw, t, rfl⟩ := hv
    refine ⟨x2 w + (x2 (z t) - z ⟨x1 t, hT' t t.2⟩ + u t), W'.add_mem (hW' w hw) (h t),
      ⟨x1 t, hT' t t.2⟩, ?_⟩
    simp only [map_add]
    ext <;> simp <;> abel

end PaperAudit.C14
