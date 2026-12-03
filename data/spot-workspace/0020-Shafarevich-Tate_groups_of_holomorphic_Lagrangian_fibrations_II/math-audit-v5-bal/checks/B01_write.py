import json, os
base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
paper = open(os.path.join(base, '..', 'paper.md'), encoding='utf-8').read()


def R(cid, outcome, err, conf, prover, note, passes, evidence, **kw):
    d = dict(claim_id=cid, outcome=outcome, error_detected=err, confidence=conf, severity=None,
             category=None, defect_location=None, exact_quote=None, evidence=evidence,
             missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[],
             passes=passes, alternate_readings=[], prover_hint=prover, prover_note=note,
             new_claim_suggested=None)
    d.update(kw)
    return d


rv = []
rv.append(R("C01", "NO_DEFECT_FOUND", False, 0.9, "unclear",
 "Cited standard result (BBF form with Fujiki relation); not formalisable, accept as citation.",
 {"restate": "X irreducible hyperkahler, dim 2n: exists integral symmetric non-degenerate q on H^2(X,Z) with c_X q(a)^n = int a^{2n}, c_X>0 a deformation invariant.",
  "attack": "n=1 (K3): q = intersection form, c_X=1, int a^2 = q(a). General case matches the Fujiki relation in Gross-Huybrechts-Joyce Part III (Fujiki constant positive, deformation invariant).",
  "proof_steps": "No proof; citation only.",
  "hypothesis_ledger": "Irreducibility and Kahler needed and stated.",
  "cross_statement": "Consistent with Rem 2.1.3 (uniqueness of non-divisible q). Citation label 'GJH03' is a label typo for GHJ03, not a mathematical defect."},
 "Standard Fujiki relation; statement matches the literature."))
rv.append(R("C02", "NO_DEFECT_FOUND", False, 0.88, "unclear",
 "Cited result of Voisin/Matsushita (also Oguiso); accept as citation.",
 {"restate": "pi: X->B Lagrangian fibration on (irreducible) hyperkahler X, F smooth fibre: H^2(X,Q)->H^2(F,Q) has rank 1.",
  "attack": "Elliptic K3: H^2(F)=Q, image nonzero since a Kahler class restricts nonzero, rank 1. Higher dimension: known theorem. No conflict.",
  "proof_steps": "Citation only.",
  "hypothesis_ledger": "Needs Kahler (nonzero image) - included in 'hyperkahler' per Def 1.1.1.",
  "cross_statement": "Used in C03; consistent with Theorem C case 2 (non-Kahler twists can have zero restriction) since 2.1.6 assumes hyperkahler."},
 "Standard result; hypotheses match."))
rv.append(R("C03", "NO_DEFECT_FOUND", False, 0.85, "unclear",
 "Image of H^2(X,R) is R*lambda with lambda rational; h|_F = c' lambda with c'!=0; rescale with c>0; Kodaira gives ampleness on the torus F.",
 {"restate": "For X hyperkahler with Lagrangian pi, F smooth fibre, h Kahler: exists c>0 with c h|_F in H^2(F,Z) and Kahler, hence ample, so the torus F is abelian.",
  "attack": "Restriction is defined over Q, so image of H^2(X,R) = (image of H^2(X,Q)) tensor R = R*lambda, lambda integral. h|_F Kahler hence nonzero, h|_F = c' lambda, choose the sign of lambda so c'>0, c=1/c'. Then c h|_F = lambda is integral and Kahler, ample by Kodaira.",
  "proof_steps": "rank one -> real multiple integral: OK (image spanned by a rational class automatically, map is Q-linear). Kahler+integral -> ample: OK. torus with ample class -> abelian: OK.",
  "hypothesis_ledger": "Uses a Kahler class on X, i.e. X hyperkahler; header 2.1.5 says 'irreducible holomorphic symplectic' but the derivation and Thm 2.1.6 are for hyperkahler X. Twists have the same fibres, so no downstream damage.",
  "cross_statement": "Consistent with C02."},
 "Argument correct; minor framing mismatch (2.1.5 says IHS, argument needs Kahler) noted, not a defect.",
 alternate_readings=["If X is only IHS (non-Kahler) there is no Kahler class and the derivation does not apply; the paper only uses it for hyperkahler X."]))
rv.append(R("C04", "NO_DEFECT_FOUND", False, 0.82, "unclear",
 "Kernel into torsion-free target is saturated in a locally free sheaf hence reflexive; pi equidimensional (Matsushita) so pi_* preserves reflexivity; extend over B^sing (codim>=2, B normal).",
 {"restate": "T_{X/B}=ker(T_X -> pi^*T_B/Tors) is reflexive; pi_*T_{X/B} reflexive; hence (2) on B^reg extends to Omega_B^[1]=j_*Omega_{B^reg} -> pi_*T_{X/B}.",
  "attack": "Kernel K of E->G, E locally free, G torsion-free: E/K embeds in G so is torsion-free, K saturated in E, hence reflexive. Equidimensional proper surjection: preimage of a codim>=2 set has codim>=2, so sections of pi_*F extend by reflexivity of F; pi_*F torsion-free since pi dominant.",
  "proof_steps": "reflexive kernel: OK; pushforward reflexive [Har80 Cor 1.7]: OK given equidimensionality (standard for Lagrangian fibrations, Matsushita), not restated; extension of (2): OK since B normal; T_{X'/B^reg} = T_{X/B}|_{X'}: OK.",
  "hypothesis_ledger": "Equidimensionality of pi used, not proved here (known). Normality of B used for codim of B^sing.",
  "cross_statement": "Matches Def 1.1.3. Lead 'Har80 needs flatness': equidimensional suffices for the Hartogs property."},
 "Every step standard; no defect."))
rv.append(R("C05", "NO_DEFECT_FOUND", False, 0.78, "unclear",
 "Reduce by Hartogs to a general point of a divisorial component of Delta; multisection = transversal slice through a general point of a component of pi^{-1}(Delta) where pi^*t = u x^m; coefficientwise computation.",
 {"restate": "pi: Y->S flat, finite type, Y,S complex manifolds; S^o = points with smooth fibre, Delta = S\\S^o; alpha holomorphic k-form on Y with alpha|Y^o = pi^*beta^o. Then beta^o extends holomorphically to S and alpha = pi^*beta.",
  "attack": "Y=C^2->C, (x,y)->x^2 (double fibre): pi^*(h dt) = 2x h(x^2) dx holomorphic iff all Laurent exponents of h are >=0, i.e. h holomorphic: consistent. Non-surjective pi (open inclusion D -> C): see alternate readings.",
  "proof_steps": "Hartogs reduction: OK (Y^o dense since flat => pi^{-1}(Delta) nowhere dense). codim Delta>=2: OK. Existence of finite cover with section: GAP, fillable (slice D through a general point of a component E of pi^{-1}(Delta) where pi^*t = u x^m; pi|_D is cyclic of degree m and the diagonal is a section of the base change). s^*F^*alpha = f^*beta^o on V^o: OK. Coordinate step (C06/C07): written only for 1-forms though the lemma is for k-forms; extends coefficientwise - GAP, fillable. Symbol k overloaded (form degree and cover degree).",
  "hypothesis_ledger": "Flatness: density of Y^o, components of pi^{-1}(Delta) dominate Delta. Finite type: harmless. Surjectivity: implicit.",
  "cross_statement": "Applied in Thm 2.1.11 to pi over U^reg, where flatness holds by miracle flatness (equidimensional map of manifolds) - implicit but true."},
 "No genuine defect; the multisection existence and the k-form case are fillable gaps.",
 alternate_readings=["Literal: S^o = pi(smooth-fibre points). For a non-surjective flat pi (open embedding of the unit disc into C) beta^o = dz/(z-2) need not extend - fails; excluded by the 2.1.7 convention (Delta = image of singular fibres, so Delta is empty) and irrelevant to the application (pi surjective). Formaliser should add surjectivity."]))
q6 = r"\beta^\circ = hdt + \sum_{i=1}^{k-1} h_i dz_i"
assert q6 in paper
rv.append(R("C06", "PROOF_DEFECT", True, 0.75, "prove",
 "With f(s,z)=(s^k,z) and beta^o = h dt + sum_{i=1}^{n-1} h_i dz_i, f^*beta^o = k h(s^k,z)s^{k-1}ds + sum_{i=1}^{n-1} h_i(s^k,z)dz_i - chain rule.",
 {"restate": "Coordinates (t,z_1..z_{n-1}) on U, (s,z) on V, f(s,z)=(s^k,z); a 1-form beta^o on U^o and its pullback.",
  "attack": "Sympy: dt -> k s^{k-1} ds, so the ds-coefficient k h(s^k,z)s^{k-1} is right. But the expansion of beta^o sums i=1..k-1 (k = cover degree) while there are n-1 coordinates z_i; the next display sums to n-1. For k<n beta^o is not a general 1-form; for k>n, z_i with i>n-1 do not exist.",
  "proof_steps": "expansion of beta^o: WRONG upper index (k-1 should be n-1); pullback formula: OK up to the suppressed argument h_i = h_i(s^k,z).",
  "hypothesis_ledger": "n here = dim S (overloads dim X = 2n); k overloads the form degree.",
  "cross_statement": "Inconsistent with the immediately following display (sum to n-1)."},
 "Script checks/C06_pullback.py: `k 2 dt-> 2*s ds ; dt/t -> 2/s ds`, `k 3 dt-> 3*s**2 ds`, confirming the coefficient $k h(s^k,z)s^{k-1}$. The defect is the upper limit: $\\beta^\\circ = h\\,dt + \\sum_{i=1}^{k-1} h_i dz_i$ uses the cover degree $k$ instead of $n-1$ (number of $z$-coordinates); the next line sums to $n-1$. Local index error; the argument survives with $n-1$.",
 severity="minor", category="Algebraic manipulation",
 defect_location="proof of Lemma 2.1.10, display expanding beta^o (l. 146)",
 exact_quote=q6, checks=["checks/C06_pullback.py"]))
rv.append(R("C07", "NO_DEFECT_FOUND", False, 0.85, "prove",
 "Write h = g/t (g holomorphic by boundedness of h t); f^*(h dt) = k g(s^k,z)/s ds holomorphic forces g(0,z)=0, so h holomorphic; h_i extend by Riemann extension.",
 {"restate": "If f^*beta^o extends holomorphically on V then h_i and h extend holomorphically to U.",
  "attack": "Sympy: with h=(g0+t g1)/t, f^*(h dt) = k g0/s + k g1 s^{k-1}: holomorphic iff g0=0. Identity h(t,z)t = h(s^k,z)s^k checked for k=1,2,3,5. f^*(dt/t)=k ds/s checked.",
  "proof_steps": "h_i(s^k,z) holomorphic on V: OK; locally bounded near s=0 => h_i bounded near t=0 (f finite surjective) => Riemann extension: OK (local, shrink V). h(s^k,z)s^{k-1} bounded => h t bounded => holomorphic: OK. 'at worst simple pole' + 'f^*(dt/t) not holomorphic' => h holomorphic: terse but correct (polar part g(0,z)dt/t pulls back to k g(0,z) ds/s, must vanish).",
  "hypothesis_ledger": "Riemann extension on smooth U. Fine.",
  "cross_statement": "Relies on C06's pullback formula, correct apart from the index typo."},
 "checks/C06_pullback.py output: `f^*(h dt) coeff = 2*g0/s + 2*g1*s  -> holomorphic iff g0=0` (and analogues for k=1,3,5); `h(t)t at t=s^k equals h(s^k)s^k: True`.",
 checks=["checks/C06_pullback.py"]))
rv.append(R("C08", "NO_DEFECT_FOUND", False, 0.8, "unclear",
 "Injective (torsion-free source, iso over B^o); surjective: iota_v sigma vanishes on Lagrangian fibres so equals pi^*beta^o over B^o; Lemma 2.1.10 over U^reg (flat by miracle flatness); beta in Omega^[1](U)=Omega(U^reg).",
 {"restate": "iota_sigma: Omega_B^[1] -> pi_*T_{X/B} is an isomorphism of sheaves on B.",
  "attack": "Smooth B case is [AR21 Thm 2.6]. Ranks agree (n) over B^o. No counterexample found.",
  "proof_steps": "iso over B^o: OK. injective: OK (Omega^[1] torsion-free). iota_v sigma = pi^*beta^o on B^o: OK (vanishes on vertical vectors since fibres Lagrangian; coefficients constant on compact connected fibres). Lemma 2.1.10 applied to pi^{-1}(U^reg)->U^reg: flatness not checked in text - GAP, fillable (equidimensional map between manifolds is flat). iota_sigma(beta)=v: OK on pi^{-1}(U^reg), extends since pi_*T_{X/B} torsion-free.",
  "hypothesis_ledger": "Uses B normal (Omega^[1](U)=Omega(U^reg)) and pi equidimensional (flatness, C04 reflexivity); both standard, not restated.",
  "cross_statement": "Consistent with C04 and with C05 applied within its hypotheses once flatness is supplied."},
 "No defect; the flatness hypothesis of Lemma 2.1.10 is supplied implicitly (equidimensional map of manifolds is flat)."))
json.dump({"reviews": rv}, open(os.path.join(base, 'audit', 'adversary_B01.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print('ok', len(rv))
