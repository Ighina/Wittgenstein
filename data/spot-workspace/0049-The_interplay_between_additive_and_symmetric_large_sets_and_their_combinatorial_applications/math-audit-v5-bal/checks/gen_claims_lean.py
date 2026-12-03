import pathlib
D = pathlib.Path(r"C:\Users\Iacopo\Documents\Github\Wittgenstein\MATH_VERIFICATION\Paper\Paper\Audit\P0049OrchestrateMathV5Bal\Claims")

ODOT = '''/-- `a ⊙_{l,k} b = l a b + k(a+b) + (k²−k)/l` (Def. 2.6, l. 128). Integer division is exact
under the standing hypothesis `l ∣ k(k−1)`. -/
def odot (l k a b : ℤ) : ℤ := l * a * b + k * (a + b) + (k ^ 2 - k) / l
'''
ODOTT = ODOT + '''
/-- `a ⊙_t b = a ⊙_{1,−t} b` (l. 137). -/
def odotT (t a b : ℤ) : ℤ := odot 1 (-t) a b
'''
OPLUST = '''/-- `a ⊕_t b = a + b − t` (l. 137). -/
def oplusT (t a b : ℤ) : ℤ := a + b - t
'''
LARGE = '''/-- Def. 2.3 (l. 77): `A` is thick in `(ℤ, op)` if every finite `F` has `x` with `F x ⊆ A`. -/
def Thick (op : ℤ → ℤ → ℤ) (A : Set ℤ) : Prop :=
  ∀ F : Finset ℤ, ∃ x : ℤ, ∀ f ∈ F, op f x ∈ A

/-- Def. 2.3 (l. 78): finite `F` with `ℤ = ⋃_{x∈F} x⁻¹A`, where `x⁻¹A = {y | op x y ∈ A}`. -/
def Syndetic (op : ℤ → ℤ → ℤ) (A : Set ℤ) : Prop :=
  ∃ F : Finset ℤ, ∀ y : ℤ, ∃ x ∈ F, op x y ∈ A

/-- Def. 2.3 (l. 79): finite `F` with `⋃_{x∈F} x⁻¹A` thick. -/
def PS (op : ℤ → ℤ → ℤ) (A : Set ℤ) : Prop :=
  ∃ F : Finset ℤ, Thick op {y : ℤ | ∃ x ∈ F, op x y ∈ A}
'''
ESYMM = '''/-- The elementary symmetric polynomial `e_j` evaluated at `X` (standard meaning). -/
def esymm {R : Type*} [CommRing R] {n : ℕ} (j : ℕ) (X : Fin n → R) : R :=
  ∑ G ∈ (Finset.univ : Finset (Fin n)).powersetCard j, ∏ s ∈ G, X s
'''
AP = "(∃ a d : ℤ, d ≠ 0 ∧ ∀ i : ℕ, i ≤ m → a + (i : ℤ) * d ∈ A)"

claims = {
"C01": ("Def 2.4, l. 90-92", r"e_j(X_1, …, X_n) = \sum_{1 \leq i_1 \leq \cdots \leq i_j \leq n} X_{i_1} \cdots X_{i_j} = \sum_{\emptyset \ne G \subseteq \{1, \ldots, n\}} \prod_{s \in G} X_s",
 "The claim is the equality of the two displayed sums (the first is the paper's definition of e_j). Index tuples `i : Fin j → Fin n` weakly increasing; variables evaluated at integers. Deviations: none.",
 "", '''∀ (n j : ℕ), 1 ≤ j → j ≤ n → ∀ X : Fin n → ℤ,
    (∑ i ∈ (Finset.univ.filter (fun i : Fin j → Fin n => ∀ a b : Fin j, a ≤ b → i a ≤ i b)),
        ∏ m : Fin j, X (i m)) =
      ∑ G ∈ (Finset.univ : Finset (Fin n)).powerset.filter (fun G => G.Nonempty), ∏ s ∈ G, X s'''),
"C02": ("l. 94", r"For all a_1, …, a_n, \prod_{j=1}^n (a_j + 1) = \sum_{j=1}^n e_j(a_1, \ldots, a_n) + 1",
 "e_j is the standard elementary symmetric polynomial (see C01 for the paper's inconsistent display). a_j integers. Deviations: none.",
 ESYMM, '''∀ (n : ℕ) (a : Fin n → ℤ),
    ∏ j : Fin n, (a j + 1) = (∑ j ∈ Finset.Icc 1 n, esymm j a) + 1'''),
"C03": ("l. 100-104", r"for l, k ≠ 0: \prod_{j=1}^n (l a_j + k) = l c + k \iff c = \sum_{j=1}^n l^{j-1} k^{n-j} e_j(a_1, \ldots, a_n) + \frac{k^n - k}{l}",
 "l, k nonzero integers (Def 2.5), a_j integers, c rational (c ∈ ℤ is the subject of l. 106). Computation in ℚ. Natural-number exponents j-1, n-j with 1 ≤ j ≤ n. Deviations: n ≥ 1 (n counts variables, l. 88).",
 ESYMM, '''∀ (n : ℕ), 1 ≤ n → ∀ (l k : ℤ), l ≠ 0 → k ≠ 0 → ∀ (a : Fin n → ℤ) (c : ℚ),
    (∏ j : Fin n, ((l : ℚ) * a j + k) = l * c + k ↔
      c = (∑ j ∈ Finset.Icc 1 n, (l : ℚ) ^ (j - 1) * (k : ℚ) ^ (n - j) * esymm j (fun i => (a i : ℚ)))
          + ((k : ℚ) ^ n - k) / l)'''),
"C04": ("l. 106", r"If k, l ∈ ℕ, then c ∈ ℤ if and only if l ∣ k(k-1).",
 "c is the number defined by l. 103, i.e. the unique rational with ∏ (l a_j + k) = l c + k; 'c ∈ ℤ' is rendered as existence of an integer solution. Statement for every number of variables n ≥ 1 and every integer tuple a. Deviations: n ≥ 1.",
 "", '''∀ (n : ℕ), 1 ≤ n → ∀ (l k : ℕ), 0 < l → 0 < k → ∀ a : Fin n → ℤ,
    ((∃ c : ℤ, ∏ j : Fin n, ((l : ℤ) * a j + k) = (l : ℤ) * c + k) ↔
      (l : ℤ) ∣ (k : ℤ) * ((k : ℤ) - 1))'''),
"C05": ("Def 2.5, l. 109-117", r"G_{l,k} = \sum_{j=1}^n l^{j-1} k^{n-j} e_j + \frac{k^n - k}{l} = \sum_{\emptyset \ne G} l^{|G|-1} k^{n-|G|} \prod_{s \in G} X_s + \frac{k^n - k}{l}",
 "Equality of the two displayed forms, l, k nonzero integers, X rational. Deviations: none.",
 ESYMM, '''∀ (n : ℕ) (l k : ℤ), l ≠ 0 → k ≠ 0 → ∀ X : Fin n → ℚ,
    (∑ j ∈ Finset.Icc 1 n, (l : ℚ) ^ (j - 1) * (k : ℚ) ^ (n - j) * esymm j X) + ((k : ℚ) ^ n - k) / l =
      (∑ G ∈ (Finset.univ : Finset (Fin n)).powerset.filter (fun G => G.Nonempty),
          (l : ℚ) ^ (G.card - 1) * (k : ℚ) ^ (n - G.card) * ∏ s ∈ G, X s) + ((k : ℚ) ^ n - k) / l'''),
"C06": ("Def 2.6, l. 119-129", r"c = a \odot_{l,k} b = \frac{1}{l}[(la+k)(lb+k) - k] = lab + k(a+b) + \frac{k^2-k}{l}",
 "For l ≠ 0 dividing k(k−1) (Def 2.6 hypothesis): the rational (1/l)[(la+k)(lb+k)−k] equals the integer `odot l k a b`, and that integer solves (la+k)(lb+k) = lc+k. Deviations: none.",
 ODOT, '''∀ (l k a b : ℤ), l ≠ 0 → l ∣ k * (k - 1) →
    (1 / (l : ℚ)) * (((l : ℚ) * a + k) * ((l : ℚ) * b + k) - k) = (odot l k a b : ℚ) ∧
      (l * a + k) * (l * b + k) = l * odot l k a b + k'''),
"C07": ("l. 131", r"Clearly, c ∈ ℤ if and only if l divides k^2 - k = k(k-1).",
 "c ∈ ℤ rendered as existence of an integer c with (la+k)(lb+k) = lc+k; for all integers a, b and l ≠ 0. Deviations: none.",
 "", '''∀ (l k a b : ℤ), l ≠ 0 →
    ((∃ c : ℤ, (l * a + k) * (l * b + k) = l * c + k) ↔ l ∣ k * (k - 1))'''),
"C08": ("l. 133", r"It is easy to verify that (ℤ, ⊙_{l,k}) is an abelian group when l ∣ k(k-1).",
 "Abelian group: commutative, associative, an identity e and an inverse for every element. Deviations: l ≠ 0 (Def 2.6).",
 ODOT, '''∀ (l k : ℤ), l ≠ 0 → l ∣ k * (k - 1) →
    (∀ a b, odot l k a b = odot l k b a) ∧
    (∀ a b c, odot l k (odot l k a b) c = odot l k a (odot l k b c)) ∧
    ∃ e : ℤ, (∀ a, odot l k a e = a ∧ odot l k e a = a) ∧ ∀ a, ∃ b, odot l k a b = e'''),
"C09": ("l. 137", r"the map h : (ℤ, +, ·) → (ℤ, ⊕_t, ⊙_t) defined by h(x) = x + t for all x ∈ ℤ is a ring isomorphism",
 "Ring isomorphism rendered as: h bijective and h(x+y) = h x ⊕_t h y, h(xy) = h x ⊙_t h y (that (ℤ,⊕_t,⊙_t) is a ring follows by transport). Deviations: none.",
 ODOTT + "\n" + OPLUST, '''∀ t : ℤ, Function.Bijective (fun x : ℤ => x + t) ∧
    ∀ x y : ℤ, (x + y) + t = oplusT t (x + t) (y + t) ∧ (x * y) + t = odotT t (x + t) (y + t)'''),
"C10": ("l. 137", r"As for t = 0, x ⊙_0 y = x · y",
 "Deviations: none.", ODOTT, '''∀ x y : ℤ, odotT 0 x y = x * y'''),
"C11": ("Thm 3.1 part 1, l. 149", r"Now if A is multiplicatively thick, then there exist a left ideal L such that L ⊆ A. But then, h(L) = L + t ⊆ A + t, which implies A + t is thick in (ℤ, ⊙t).",
 "The theorem's statement is missing from the manuscript; this is the statement of part 1 as asserted in its proof. Thick via the elementwise Def. 2.3 for the operations · and ⊙_t; A + t = image of A under x ↦ x + t. Deviations: none.",
 ODOTT + "\n" + LARGE, '''∀ (t : ℤ) (A : Set ℤ), Thick (fun a b => a * b) A → Thick (odotT t) ((fun x => x + t) '' A)'''),
"C12": ("Thm 3.1 part 2, l. 151", r"Again if A is multiplicative syndetic ... This shows that A + t is syndetic in (ℤ, ⊙t).",
 "Statement of part 2 as asserted in its proof; syndetic via Def. 2.3. Deviations: none.",
 ODOTT + "\n" + LARGE, '''∀ (t : ℤ) (A : Set ℤ), Syndetic (fun a b => a * b) A →
    Syndetic (odotT t) ((fun x => x + t) '' A)'''),
"C14": ("Thm 3.2, l. 157", r"For every t ∈ ℤ, each piecewise syndetic set in (ℤ, ⊕t) is piecewise syndetic in (ℤ, +).",
 "Piecewise syndetic via the elementwise Def. 2.3 (l. 79) in (ℤ, ⊕_t) and (ℤ, +); l. 79 states it is equivalent to the ultrafilter characterisation. Deviations: none.",
 OPLUST + "\n" + LARGE, '''∀ (t : ℤ) (A : Set ℤ), PS (oplusT t) A → PS (fun a b => a + b) A'''),
"C19": ("l. 171", r"A = n ⊙t B = {t(t + 1) − tn + nx − tx : x ∈ B} = {t(t + 1) − tn + (n − t)x : x ∈ B}",
 "Pointwise identity behind the set identity. Deviations: none.", ODOTT,
 '''∀ t n x : ℤ, odotT t n x = t * (t + 1) - t * n + (n - t) * x'''),
"C20": ("l. 169-171", r"Choose n ∈ ℤ* such that n⁻¹A ∈ q, hence B = n⁻¹A is an additive piecewise syndetic set. But then A = n ⊙t B ... is again an additive piecewise syndetic set.",
 "The step: for t ≠ 0 (the proof assumes t ≠ 0, l. 169) and n ∈ ℤ* = ℤ \\ {0}, the image n ⊙_t B of an additively piecewise syndetic B is additively piecewise syndetic. PS via Def. 2.3 for +. Deviations: none.",
 ODOTT + "\n" + LARGE, '''∀ (t n : ℤ), t ≠ 0 → n ≠ 0 → ∀ B : Set ℤ, PS (fun a b => a + b) B →
    PS (fun a b => a + b) ((fun x => odotT t n x) '' B)'''),
"C22": ("Thm 3.5, l. 187", r"Let t ∈ Z, and A be a syndetic set in (Z, ⊙t). Then A is additively piecewise syndetic.",
 "Syndetic in (ℤ,⊙_t) and PS in (ℤ,+) via Def. 2.3. Deviations: none.",
 ODOTT + "\n" + LARGE, '''∀ (t : ℤ) (A : Set ℤ), Syndetic (odotT t) A → PS (fun a b => a + b) A'''),
"C23": ("l. 189-191", r"C = s^{-1}A ... Then A = s ⊙t C = t(t+1) - ts + {(s-t)·y : y ∈ C}",
 "C = s⁻¹A = {y | s ⊙_t y ∈ A}; the step asserts A = s ⊙_t C (image). Context hypotheses of the proof (A syndetic, C central) are not included: the asserted equality is a set identity the proof uses without them. Deviations: none.",
 ODOTT, '''∀ (t s : ℤ) (A : Set ℤ), (fun y => odotT t s y) '' {y : ℤ | odotT t s y ∈ A} = A'''),
"C54": ("l. 208", r"every multiplicatively piecewise syndetic set contains A.P. of arbitrary length",
 "PS in (ℤ,·) via Def. 2.3. A.P. of length m: a, a+d, …, a+md with d ≠ 0 (non-degenerate, as in van der Waerden). Deviations: d ≠ 0 is the reading of 'A.P.'; with d = 0 allowed the claim is trivial for every nonempty set.",
 LARGE, "∀ A : Set ℤ, PS (fun a b => a * b) A → ∀ m : ℕ, " + AP),
"C26": ("Thm 4.2, l. 210", r"For every t ∈ Z, ⊙t-piecewise syndetic sets contain A.P. of arbitrary length.",
 "PS in (ℤ,⊙_t) via Def. 2.3; A.P. a, a+d, …, a+md with d ≠ 0. Deviations: d ≠ 0 is the reading of 'A.P.' (with d = 0 the claim is trivial).",
 ODOTT + "\n" + LARGE, "∀ (t : ℤ) (A : Set ℤ), PS (odotT t) A → ∀ m : ℕ, " + AP),
"C34": ("l. 236", r"n ⊙_{l,k} A = (kn + \frac{k^2 - k}{l}) + (ln+k) · A",
 "Pointwise identity behind the set identity; hypotheses l ≠ 0, l ∣ k(k−1) from Def 2.6 (the paper has l ∣ (k−1), which implies it). Deviations: none.",
 ODOT, '''∀ (l k n x : ℤ), l ≠ 0 → l ∣ k * (k - 1) →
    odot l k n x = (k * n + (k ^ 2 - k) / l) + (l * n + k) * x'''),
"C35": ("Thm 4.8 (1), l. 269-271", r"If l (≠ 1), k ∈ ℤ such that l | (k − 1), then for every n ∈ ℤ, If A is piecewise syndetic/syndetic in (ℤ,+), then n ⊙_{l,k} A is piecewise syndetic/syndetic in (ℤ,+).",
 "Syndetic half. Deviations: l ≠ 0 made explicit (⊙_{l,k} divides by l; Def 2.6 l. 119 requires l ≠ 0).",
 ODOT + "\n" + LARGE, '''∀ (l k n : ℤ), l ≠ 0 → l ≠ 1 → l ∣ k - 1 → ∀ A : Set ℤ,
    Syndetic (fun a b => a + b) A → Syndetic (fun a b => a + b) ((fun x => odot l k n x) '' A)'''),
"C36": ("Thm 4.8 (1), l. 269-271", r"If A is piecewise syndetic/syndetic in (ℤ,+), then n ⊙_{l,k} A is piecewise syndetic/syndetic in (ℤ,+).",
 "Piecewise syndetic half. Deviations: l ≠ 0 made explicit (Def 2.6, l. 119).",
 ODOT + "\n" + LARGE, '''∀ (l k n : ℤ), l ≠ 0 → l ≠ 1 → l ∣ k - 1 → ∀ A : Set ℤ,
    PS (fun a b => a + b) A → PS (fun a b => a + b) ((fun x => odot l k n x) '' A)'''),
"C38": ("Thm 4.8 (1)(b), l. 273", r"(b) if A is a syndetic set in (ℤ, ⊙_{l,k}), then A is syndetic in (ℤ,+).",
 "Under the theorem's hypotheses l ≠ 1, l ∣ k−1. Deviations: l ≠ 0 made explicit (Def 2.6, l. 119).",
 ODOT + "\n" + LARGE, '''∀ (l k : ℤ), l ≠ 0 → l ≠ 1 → l ∣ k - 1 → ∀ A : Set ℤ,
    Syndetic (odot l k) A → Syndetic (fun a b => a + b) A'''),
"C39": ("Thm 4.8 (2), l. 275", r"2. Every ⊙_{l,k}-piecewise syndetic set contains A.P. of arbitrary length.",
 "Under l ≠ 1, l ∣ k−1. A.P. with d ≠ 0. Deviations: l ≠ 0 made explicit (Def 2.6); d ≠ 0 is the reading of 'A.P.'.",
 ODOT + "\n" + LARGE, "∀ (l k : ℤ), l ≠ 0 → l ≠ 1 → l ∣ k - 1 → ∀ A : Set ℤ, PS (odot l k) A → ∀ m : ℕ, " + AP),
"C43": ("Thm 4.10, l. 294", r"the equation (a + b)/2 = c ⊙_{l,k} d is P.R. In particular, for l = 1; k = −1, a + b = 2(cd + c + d) is P.R.",
 "The 'in particular' asserts that the equation (a+b)/2 = c ⊙_{1,−1} d is the equation a + b = 2(cd+c+d); rendered as equivalence for all integers (division in ℚ). Deviations: none.",
 ODOT, '''∀ a b c d : ℤ, (((a + b : ℚ) / 2 = (odot 1 (-1) c d : ℚ)) ↔ a + b = 2 * (c * d + c + d))'''),
"C46": ("Cor 4.12, l. 306-307", r"x + P(y − x) = z ⊙_{l,k} w ... In particular for l = 1; k = −1, x + P(y − x) = z + w + zw",
 "The specialisation asserts z ⊙_{1,−1} w = z + w + zw. Deviations: none.",
 ODOT, '''∀ z w : ℤ, odot 1 (-1) z w = z + w + z * w'''),
}

for cid, (where, verb, trans, defs, body) in claims.items():
    s = f'''import Mathlib

/-!
Claim {cid} — {where}.

Verbatim: "{verb}"

Translation: {trans}
-/

namespace PaperAudit.{cid}

{defs}
def claim : Prop :=
  {body}

end PaperAudit.{cid}
'''
    (D / f"{cid}.lean").write_text(s, encoding="utf-8")
print(len(claims))
