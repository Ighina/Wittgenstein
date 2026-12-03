import json, io, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
paper = io.open(r"../paper.md", encoding="utf-8").read()
Q28 = r"\( (O(k \log \log n), O(k \cdot n^{1/k} \cdot \log^{2.5}(n) \cdot \log(k) \cdot \log(1/\gamma)/\epsilon)) \)-accurate with probability \( 1 - \gamma \)"
Q29 = r"= O\left(k \cdot n^{1/k} \cdot \log^{2.5}(n) \cdot \log(k) \cdot \log(1/\gamma)/\epsilon\right)"
Q30 = r"\( (O(k \log \log n), O(\sqrt{k} \cdot n^{1/(2k)} \cdot \log^{2.5}(n) \cdot \log(k) \cdot \sqrt{\log(2/\delta)} \cdot \log(1/\gamma)/\epsilon)) \)-accurate"
Q31 = r"reducing the additive error to $O(\sqrt{k n^{1/(2k)}}/\varepsilon)$"
for q in (Q28, Q29, Q30, Q31):
    assert q in paper, q

k1 = (r"At $k=1$ (allowed: $k\in\mathbb{Z}^+$, l.197/210; the restriction $k\ge2$ of l.222 is only for Thms 4.3/4.4) $\log k=0$, so the claimed additive term is identically $0$ for every constant $C$. "
      r"Impossibility witness: path graph on $n$ vertices, all weights $\eta<1/(\alpha-1)$ with $\alpha=C\log\log n$; neighbour $G'$ raises one edge $(u,v)$ by 1. With $\beta=0$, accuracy forces $\tilde d(u,v)\in[\eta,\alpha\eta]$ under $G$ and $\in[1+\eta,\alpha(1+\eta)]$ under $G'$ (disjoint). DP needs $1-\gamma\le e^{\varepsilon}\gamma+\delta$; checks/C28_k1_impossibility.py: `eps=1 gamma=0.1 delta=0.01: need 0.900 <= 0.282? False`. "
      r"Root cause is the step $\log(n\cdot k n^{1/k}/\gamma)=O(\log n\log k\log(1/\gamma))$ (C29), false at $k=1$: checks/C29_logk.py `k=1 n=2 gamma=0.5: LHS=3.0000 RHS/C=0.0`; for $k\ge2$ it holds with $C\approx3.5$ (base 2) / $7.3$ (base e). Fix: $\log(k+1)$ or $k\ge2$.")

R = []
R.append(dict(claim_id="C25", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.8, severity=None, category=None,
  defect_location=None, exact_quote=None,
  evidence=r"Under the reading $\varepsilon/(4\sqrt{2s\log(2/\delta)})$ (square root over the whole product; the OCR drops the vinculum), Lemma 2.2 with total budget $\varepsilon/2$ and $s$ mechanisms gives exactly per-mechanism $\frac{\varepsilon/2}{2\sqrt{2s\log(2/\delta)}}$, so $(\varepsilon/2,\delta)$ for the trees; pure-DP mechanisms satisfy the $(\cdot,\delta/2k)$ hypothesis a fortiori (l.89). Noise $\mathrm{Lap}(4\sqrt{2|S|\log(2/\delta)}\log n/\varepsilon)$ is Lemma 3.2's $\mathrm{Lap}(\log n/\varepsilon'')$ at the per-tree budget and yields the $\sqrt s\sqrt{\log(2/\delta)}$ in (5). The literal no-sqrt reading would still be private but would contradict (5), so the sqrt reading is the intended one. GAP (not a finding): Lemma 2.1 as stated needs each of the $k=2$ mechanisms to be $(\varepsilon/2,\delta/2)$; the tree part is $(\varepsilon/2,\delta)$, so literal Lemma 2.1 gives only $(\varepsilon,2\delta)$. Standard heterogeneous basic composition (sum of $\delta$'s: $\delta+0$) gives $(\varepsilon,\delta)$.",
  missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[],
  passes=dict(restate="s pure mechanisms each eps/(4 sqrt(2 s log(2/delta)))-DP compose to (eps/2,delta)-DP; with eps/2-DP input perturbation total (eps,delta)-DP.",
    attack="Recomputed Lemma 2.2 instantiation with eps->eps/2, k->s: matches. delta in (0,1], eps/2 in (0,1]: hypotheses of Lemma 2.2 OK.",
    proof_steps="per-tree budget OK (sqrt reading); noise scale OK; advanced composition OK; basic composition GAP (Lemma 2.1 homogeneous form, true by general basic composition).",
    hypothesis_ledger="Lemma 2.2: eps,delta in (0,1], k in N - satisfied. Lemma 2.1: homogeneous (eps/k,delta/k) - not literally satisfied.",
    cross_statement="Consistent with (5) l.433 and Theorem 3.1 Algorithm 1 under sqrt reading."),
  alternate_readings=["eps/(4*sqrt(2)*s*log(2/delta)) literal: still DP but error linear in s, contradicting (5); not the intended reading."],
  prover_hint="unclear", prover_note="DP composition not modelled; if formalised, check eps/2/(2 sqrt(2 s L)) = eps/(4 sqrt(2 s L)) algebraically.",
  new_claim_suggested=None))
R.append(dict(claim_id="C26", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.85, severity=None, category=None,
  defect_location=None, exact_quote=None,
  evidence=r"With $s=\sqrt n/(\log n\sqrt L)$, $L=\log(2/\delta)$, and $\log(2sn/\gamma)=O(\log n\log(1/\gamma))$ (Prop. E.2, $\alpha=2sn\ge2$): checks/C26_balancing.py prints `b5/target = L**(-1/4)`, `b2/target = L**(-1/4)`. Both bounds are actually $n^{1/4}\log^2 n\,L^{1/4}\log(1/\gamma)/\varepsilon$; since $L\ge\log 2$, $L^{1/4}\le 1.096\sqrt L$, so the stated bound (with $\sqrt L$) holds (loose, not wrong). If $\delta$ is so small that $s<1$ (clamp $s=1$), bound (2) stays below the target (`worst b2(s=1)/target ratio in s<1 regime: 0.466`). The chosen $s$ is not the exact balance point ($\sqrt n/\sqrt{L\log n}$) but any $s$ giving both bounds $\le$ target suffices.",
  missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=["checks/C26_balancing.py"],
  passes=dict(restate="max(b5,b2) <= C n^{1/4} log^2 n sqrt(log(2/delta)) log(1/gamma)/eps for s as chosen.",
    attack="delta->0 (s<1), delta=1, n=2: survives.",
    proof_steps="(5) from Lemma 3.2 at per-tree budget OK; Prop E.2 OK; substitution OK (bound loose by L^{1/4}).",
    hypothesis_ledger="n>=2, gamma<=1/2 needed for Prop E.2; implicit s integer/>=1 handled by clamp.",
    cross_statement="Matches Theorem 3.2 statement l.173/426."),
  alternate_readings=[], prover_hint="prove",
  prover_note="Pure exponent algebra: both bounds equal n^{1/4} log^2 n L^{1/4} log(1/g)/eps; use L^{1/4} <= (log 2)^{-1/4} L^{1/2}.",
  new_claim_suggested=None))
R.append(dict(claim_id="C27", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.7, severity=None, category=None,
  defect_location=None, exact_quote=None,
  evidence=r"Cited result (ACE+20 tree-padding / spanning-tree cover: $k n^{1/k}$ trees, each vertex $v$ has a tree with stretch $O(k\log\log n)$ for all pairs $(v,u)$). The paper's per-pair restatement is implied by the per-vertex form (take $T_u$). Sanity: $k=1$ gives $n$ trees and stretch $O(\log\log n)$, satisfiable by $n$ shortest-path trees (stretch 1). $k n^{1/k}$ is non-integer in general - read as a ceiling. Not checked against the source text (no external lookup).",
  missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[],
  passes=dict(restate="forall k>=1 exists family of ceil(k n^{1/k}) spanning trees with forall u,v exists T: d_T(u,v) <= C k loglog n d_G(u,v).",
    attack="k=1 and large k (k n^{1/k} >= n trivially satisfiable by shortest-path trees); tiny n where loglog n <= 0 is a convention issue only.",
    proof_steps="cited, no proof.", hypothesis_ledger="G connected, nonnegative weights (standing).",
    cross_statement="Consistent with intro l.41 and l.191."),
  alternate_readings=["For tiny n, log log n <= 0; O(k log log n) must be read as O(k max(1, log log n))."],
  prover_hint="unclear", prover_note="Cited external graph theorem; not formalisable here.", new_claim_suggested=None))
R.append(dict(claim_id="C28", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.8, severity="minor", category="Counterexample",
  defect_location="Theorem 4.1 statement (l.197), via the log-simplification in its proof (l.201-204)", exact_quote=Q28,
  evidence=k1 + r" For $k\ge2$ the proof is sound (basic composition over $kn^{1/k}$ trees, union bound with $\gamma/(kn^{1/k})$, $d_T\ge d_G$ for spanning trees gives the lower side).",
  missing_hypothesis="k >= 2 (or replace log(k) by log(k+1))",
  stated_elsewhere="k >= 2 is stated only for Section 4.2 (l.222, Theorems 4.3/4.4), not for Theorem 4.1 which says k in Z^+",
  counterexample="k=1, eps=1, gamma=0.1: path graph with weights eta<1/(alpha-1); no eps-DP algorithm can have additive error 0 and multiplicative O(log log n) (DP inequality 0.9 <= e*0.1 fails).",
  checks=["checks/C28_k1_impossibility.py", "checks/C29_logk.py"],
  passes=dict(restate="forall gamma in (0,1/2], k in Z+, eps in (0,1]: exists eps-DP alg, (C k loglog n, C k n^{1/k} log^{2.5} n log k log(1/g)/eps)-accurate w.p. 1-g.",
    attack="k=1 makes additive term 0: refuted by DP indistinguishability; k>=2 survives.",
    proof_steps="Lemma 4.1 trees OK; per-tree eps/(k n^{1/k}) + basic composition OK (non-integer count GAP); union bound OK; Prop E.2 simplification WRONG at k=1 (C29); min over trees OK.",
    hypothesis_ledger="k in Z+ stated; proof implicitly needs log k bounded below (k>=2).",
    cross_statement="Same defect in Theorem 4.2 (C30); Theorems 4.3/4.4 avoid it via k>=2."),
  alternate_readings=["If log(k) is read as max(1,log k) or Õ-style, the claim holds for all k."],
  prover_hint="refute", prover_note="Refute the log-simplification at k=1 (log 1 = 0 while LHS = log(n^2/g) > 0); the DP impossibility is informal.",
  new_claim_suggested=None))
R.append(dict(claim_id="C29", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.88, severity="minor", category="Counterexample",
  defect_location="proof of Theorem 4.1, second display (l.204)", exact_quote=Q29,
  evidence=r"Claim: $\log\big(\frac{n}{\gamma/(kn^{1/k})}\big)\le C\log n\log k\log(1/\gamma)$ for all $n\ge2$, $k\in\mathbb{Z}^+$, $\gamma\in(0,1/2]$. At $k=1$ RHS $=0$, LHS $=\log(n^2/\gamma)>0$. checks/C29_logk.py: `base=2 k=1 n=2 gamma=0.5: LHS=3.0000 RHS/C=0.0` (same for base e). For $k\ge2$: `worst ratio = 3.500` (base 2), `7.285` (base e), consistent with $\log\alpha=(1+1/k)\log n+\log k\le C\log n\log k$ once $\log k\ge\log2$. Prop. E.2(2) itself is fine; the misstep is bounding $\log(nkn^{1/k})$ by $O(\log n\cdot\log k)$, which needs $\log k$ bounded away from 0.",
  missing_hypothesis="k >= 2", stated_elsewhere="Only for Section 4.2 (l.222); Theorem 4.1 allows k in Z^+ (l.197)",
  counterexample="k=1, n=2, gamma=1/2: LHS = log 8 > 0 = RHS.", checks=["checks/C29_logk.py"],
  passes=dict(restate="exists C, forall n>=2, k>=1, g in (0,1/2]: log(n k n^{1/k}/g) <= C log n log k log(1/g).",
    attack="k=1 boundary: fails.",
    proof_steps="Prop E.2(2) with alpha=n k n^{1/k} OK; log alpha = O(log n log k) WRONG at k=1.",
    hypothesis_ledger="alpha>=2 OK; implicit k>=2 unstated.",
    cross_statement="Same simplification reused in Thm 4.2 proof (l.447) and (3) l.341 (there k>=2, fine)."),
  alternate_readings=[], prover_hint="refute", prover_note="Witness k=1, n=2, gamma=1/2: Real.log 1 = 0 so RHS=0 < log 8.",
  new_claim_suggested=None))
R.append(dict(claim_id="C30", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.78, severity="minor", category="Counterexample",
  defect_location="Theorem 4.2 statement (l.210 / l.443), via its proof display (l.447)", exact_quote=Q30,
  evidence=k1 + r" For $(\varepsilon,\delta)$: the statement must hold for every $\delta\in(0,1]$; take $\delta=0.01$: `need 0.900 <= 0.282? False`. For $k\ge2$: under the sqrt reading of the per-tree budget $\varepsilon/(2\sqrt{2kn^{1/k}\log(2/\delta)})$ (Lemma 2.2 with $kn^{1/k}$ mechanisms), Cor. 4.1 gives $\sqrt{kn^{1/k}}=\sqrt k\,n^{1/(2k)}$ times $\sqrt{\log(2/\delta)}\log^{1.5}n\log(nkn^{1/k}/\gamma)$, matching the stated bound. The literal printed budget (no sqrt over the count) would make the error linear in $kn^{1/k}$ - read as a typesetting loss.",
  missing_hypothesis="k >= 2 (or log(k+1))", stated_elsewhere="Only for Theorems 4.3/4.4 (l.222, 356)",
  counterexample="k=1, eps=1, gamma=0.1, delta=0.01: additive term is 0; path graph with tiny weights, DP inequality fails.",
  checks=["checks/C28_k1_impossibility.py", "checks/C29_logk.py"],
  passes=dict(restate="forall g in (0,1/2], k in Z+, eps,delta in (0,1]: exists (eps,delta)-DP alg, (C k loglog n, C sqrt k n^{1/(2k)} log^{2.5} n log k sqrt(log(2/delta)) log(1/g)/eps)-accurate w.p. 1-g.",
    attack="k=1: additive term 0, refuted; k>=2 survives.",
    proof_steps="advanced composition over k n^{1/k} trees OK (sqrt reading); union bound OK; log simplification WRONG at k=1; stretch via Lemma 4.1 OK.",
    hypothesis_ledger="k in Z+ stated; implicit k>=2.",
    cross_statement="Same as C28; intro l.41 states a different (smaller) exponent - see C31."),
  alternate_readings=["log(k) read as max(1,log k): holds."],
  prover_hint="refute", prover_note="Same k=1 witness as C29: log 1 = 0 kills the additive term.", new_claim_suggested=None))
R.append(dict(claim_id="C31", outcome="PROOF_DEFECT", error_detected=True, confidence=0.85, severity="minor", category="Cross-statement inconsistency",
  defect_location="Introduction, Section 1 (l.41; repeated l.51)", exact_quote=Q31,
  evidence=r"$\sqrt{k n^{1/(2k)}}=\sqrt k\,n^{1/(4k)}$, whereas Theorem 4.2 (l.210), Theorem 4.4 (l.356), the abstract (l.6) and l.43 all give $\sqrt k\,n^{1/(2k)}$ (= $\sqrt{kn^{1/k}}$, the advanced-composition count over $kn^{1/k}$ trees). checks/C31_intro_exponent.py: `Thm4.2 / intro = n**(1/(4*k))`, e.g. $n=2^{20},k=1$: ratio 32. The intro thus claims a polynomially smaller additive error than anything proved; the correct expression is $\tilde O(\sqrt{kn^{1/k}}/\varepsilon)$. The intro also drops the polylog ($O$ instead of $\tilde O$).",
  missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=["checks/C31_intro_exponent.py"],
  passes=dict(restate="Intro: (eps,delta) additive error O(sqrt(k n^{1/(2k)})/eps).",
    attack="Compare with Thm 4.2/4.4: exponent 1/(4k) vs 1/(2k).",
    proof_steps="advanced composition over |T|=k n^{1/k} gives sqrt(|T|)=sqrt(k) n^{1/(2k)}; intro has n^{1/(2k)} inside the sqrt - WRONG.",
    hypothesis_ledger="n/a",
    cross_statement="Inconsistent with l.6, l.43, l.210, l.356, l.443, l.451."),
  alternate_readings=["Typo for sqrt(k n^{1/k}); under that reading consistent."],
  prover_hint="refute", prover_note="sqrt(k*n^(1/(2k))) < sqrt(k)*n^(1/(2k)) strictly for n>1; e.g. n=2^20,k=1 ratio 32.",
  new_claim_suggested=None))
R.append(dict(claim_id="C49", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.75, severity=None, category=None,
  defect_location=None, exact_quote=None,
  evidence=r"Theorem 3.2 gives $O(n^{1/4}\log^2 n\sqrt{\log(2/\delta)}\log(1/\gamma)/\varepsilon)$; BDG+24 lower bound is $\Omega(n^{1/4}/\sqrt{\log n})$ (l.65). Gap $\log^{2.5}n$ is polylog in the usual regime (constant $\varepsilon,\gamma$, $\delta=1/\mathrm{poly}(n)$, where $\sqrt{\log(2/\delta)}=O(\sqrt{\log n})$). For $\delta=2^{-n}$ the factor $\sqrt{\log(2/\delta)}$ is not polylog, and the lower bound is for sufficiently small constant $\varepsilon$ - the 'matches' claim is regime-dependent but standard; not a mathematical error. Not checked against the BDG+24 text.",
  missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[],
  passes=dict(restate="Upper O~(n^{1/4}/eps) matches lower Omega~(n^{1/4}) up to polylog.",
    attack="delta super-polynomially small, eps->0: comparison regime-dependent.",
    proof_steps="comparison only.", hypothesis_ledger="implicit: eps constant, delta=1/poly(n).",
    cross_statement="Consistent with l.4, 27, 65, 360 (Thm 3.2 and C26 verified)."),
  alternate_readings=["Literal for all delta: not polylog-tight when log(1/delta) >> polylog n; standard regime: holds."],
  prover_hint="unclear", prover_note="Comparison with an external lower bound; not formalisable.", new_claim_suggested=None))
json.dump({"reviews": R}, io.open("audit/adversary_D.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok", len(R))
