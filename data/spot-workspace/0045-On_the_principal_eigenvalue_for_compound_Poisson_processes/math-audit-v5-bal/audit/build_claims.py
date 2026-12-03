"""Builds claims.json for the 0045 audit (raw strings keep the LaTeX quotes exact)."""
import json, pathlib

C = []
def add(cid, label, typ, loc, sl, pl, kq, rest, assum, defs, dep, cited, strat, formal, fnote, target, errs):
    C.append(dict(claim_id=cid, label=label, type=typ, location=loc, statement_lines=sl,
                  proof_lines=pl, key_quote=kq, restatement=rest, assumptions=assum,
                  definitions=defs, depends_on=dep, cited_results=cited, proof_strategy=strat,
                  formalizable=formal, formalizability_note=fnote, verification_target=target,
                  error_potential=errs))

STD = ["stated: D bounded open set in R^d (l. 27)", "stated: X compound Poisson, rate r>0, jumps i.i.d. with law mu, mu({0})=0 (l. 71)"]
C41 = "stated: Condition 4.1 — J_1 has a symmetric pdf j (l. 161); item 2 of Condition 4.1 is referenced (l. 170) but missing from the text"

add("C01", "Theorem 2.1", "THEOREM", "2 Main results", [29, 31], [256, 372],
    r"(r / |D|) ∫_D ∫_{D^c} j(y − x) dy dx",
    "For a compound Poisson process X with rate r>0 satisfying Condition 4.1 and a bounded open D in R^d, the principal eigenvalue of the killed semigroup equals lambda_1^X(D) = (r/|D|) int_D int_{D^c} j(y-x) dy dx = r(1-alpha), alpha = (1/|D|) int_D int_D j(y-x) dy dx.",
    STD + [C41, "implicit: lambda_1 defined through (3.2) / spectral representation (3.1)"],
    ["lambda_1^X(D) principal eigenvalue (l. 85, 3.2)", "j pdf of J_1 (l. 27)"],
    ["C07", "C08", "C13", "C16", "C17", "C18", "C19", "C20", "C21"], [],
    "Compare the jump decomposition (3.3) with (3.2); Lemma 4.5 gives conditional survival probability -> alpha uniformly, so A(x,n,D) ~ alpha^n.",
    "NO", "Requires killed Lévy semigroups, principal eigenvalues and stochastic exit times, none of which exist in Mathlib; statement cannot be made faithful without building that theory.",
    "informal", ["formula equals only the Rayleigh quotient of 1_D; the true eigenvalue is r(1-mu_1) with mu_1 >= alpha"])

add("C02", "(2.1)", "DERIVATION", "2 Main results", [37, 41], None,
    r"∫_{(D^*)^c} j^*(y − x) dy dx",
    "From Theorem 2.1 and Riesz's inequality: lambda_1^X(D) >= (r/|D|) int_{D*} int_{(D*)^c} j*(y-x) dy dx = lambda_1^{X*}(D*).",
    STD + [C41], ["D* centered ball with |D*|=|D| (l. 118)", "j* symmetric decreasing rearrangement (l. 120)"],
    ["C01", "C03"], ["[1] — general Lévy Faber–Krahn"],
    "int_D int_{D^c} j = |D| - int_D int_D j, then Riesz; second equality is Theorem 2.1 applied to X*.",
    "NO", "Depends on the eigenvalue formula of Theorem 2.1 (probabilistic objects not in Mathlib).",
    "informal", ["inherits any error of Theorem 2.1", "X* must satisfy Condition 4.1 for the second equality"])

add("C03", "Riesz rearrangement for (2.1)", "APPLICATION", "2 Main results", [33, 35], None,
    r"∫_D ∫_D j(y − x) dy dx ≤ ∫_{D^*} ∫_{D^*} j^*(y − x) dy dx",
    "int_D int_D j(y-x) dy dx <= int_{D*} int_{D*} j*(y-x) dy dx, by Riesz [8, Thm 3.9] with f=h=1_D, g=j.",
    ["j >= 0 with level sets of finite measure (pdf)"], ["j* (l. 118-122)"], [], ["[8, Theorem 3.9] Riesz rearrangement"],
    "Direct citation.", "NO", "Riesz rearrangement inequality is not in Mathlib.", "citation", ["hypotheses of Riesz must hold for j"])

add("C04", "Corollary 2.2 (inequality)", "COROLLARY", "2 Main results", [43, 46], [50, 50],
    r"then the following Faber-Krahn inequality holds",
    "If j is radially symmetric and strictly decreasing then lambda_1^X(D) >= lambda_1^{X*}(D*).",
    STD, ["X* symmetrization (l. 318)"], ["C02"], ["[1]"],
    "From (2.1).", "NO", "Principal eigenvalues of killed processes not in Mathlib.", "informal",
    ["proof depends on Theorem 2.1"])

add("C05", "Corollary 2.2 (equality case)", "COROLLARY", "2 Main results", [48, 48], [50, 50],
    r"Furthermore, the equality above holds if and only if \( D \) is a ball.",
    "Under the hypotheses of Corollary 2.2, lambda_1^X(D) = lambda_1^{X*}(D*) iff D is a ball.",
    STD, [], ["C01", "C02"], ["[8, Theorem 3.9] strict Riesz"],
    "Equality in (2.1) forces equality in Riesz; strict decrease gives D a translate of D* (by Theorem 2.1's formula).",
    "NO", "Same as C04.", "informal",
    ["'D is a ball' only up to null sets (D open, B minus a point)", "proof through Theorem 2.1 formula"])

add("C06", "(3.1) spectral representation of SHC", "DERIVATION", "3 Preliminaries", [87, 97], None,
    r"\sum_{n=1}^\infty e^{-t \lambda_n^Y} \left( \int_D \varphi_n^Y(y) dy \right)^2",
    "Under a discrete spectrum with ONB {phi_n} and transition density p_D, Q_D^Y(t) = int_D int_D p_D = sum_n e^{-t lambda_n} (int_D phi_n)^2.",
    ["stated assumption: discrete spectrum, ONB of eigenfunctions (l. 85)", "stated: Y admits transition density p_D (l. 87)"],
    [], [], [], "Integrate the eigenfunction expansion of p_D.", "NO", "Spectral theory of killed semigroups.", "informal",
    ["compound Poisson processes have no transition density (atom at no-jump)"])

add("C07", "(3.2) eigenvalue from SHC", "DERIVATION", "3 Preliminaries", [99, 103], None,
    r"\lambda_1^Y(D) = - \lim_{t \to \infty} \frac{\ln Q_D^Y(t)}{t}",
    "From (3.1), lambda_1 = -lim_{t->inf} ln Q_D(t)/t.",
    ["implicit: int_D phi_1 != 0 and lambda_1 < lambda_2 or summability"], [], ["C06"], [],
    "Leading term of (3.1).", "NO", "Depends on (3.1).", "informal", ["needs int_D phi_1 != 0"])

add("C08", "(3.3) jump decomposition", "DERIVATION", "3 Preliminaries", [105, 116], None,
    r"&= \sum_{n=0}^\infty e^{-rt} \frac{(r t)^n}{n!} \int_D A(x, n, D) dx,",
    "Q_D^X(t) = sum_n e^{-rt}(rt)^n/n! int_D A(x,n,D) dx with A(x,n,D) = P_x(S_1..S_n in D).",
    STD, ["A(x,n,D) (l. 116)"], [], [], "Condition on N_t = n; independence of N and the jumps.",
    "NO", "Requires exit times of a càdlàg process.", "informal", [])

add("C09", "Characteristic function of X_t (l. 74)", "EQUATION", "3 Preliminaries", [73, 77], None,
    r"\sum_{n=0}^{\infty} e^{-rt} \frac{(rt)^n}{n!} \phi(\xi)^n = \exp \left(-rt \int_{\mathbb{R}^d} (1 - e^{i\xi \cdot y}) \mu(dy)\right)",
    "For r>0, t>=0 and the complex number z = phi(xi) with |z|<=1: sum_n e^{-rt}(rt)^n/n! z^n = exp(-rt(1-z)); with mu a probability measure, 1-z = int (1-e^{i xi y}) mu(dy).",
    ["mu probability measure (l. 71)"], ["phi(xi) = E e^{i xi J_1} (l. 71)"], [], [],
    "Exponential series.", "YES", "Rendered with z := phi(xi); the step 1 - phi = int(1-e^{i xi y}) dmu uses mu(R^d)=1.",
    "lean", ["sign of the exponent"])

add("C10", "Lemma 4.3 (local CLT)", "LEMMA", "4.1", [172, 180], None,
    r"Suppose that \( \operatorname{Var}(J_1) < \infty \) and there exists a positive integer \( k \)",
    "If J_i iid with density, Var(J_1) < inf and |phi|^k integrable for some k, then the density j_n of S_n/sqrt(n Var J_1) converges uniformly to the standard Gaussian density.",
    ["stated: Var finite, |phi|^k integrable"], [], [], ["[5, XV.5 Theorem 2] (Feller)"],
    "Citation.", "NO", "Local CLT not in Mathlib.", "citation",
    ["for d>1 the limit is standard Gaussian only for isotropic covariance; Feller's result is one-dimensional; mean zero needed"])

add("C11", "Lemma 4.4", "LEMMA", "4.1", [182, 190], [192, 230],
    r"\lim_{n \to \infty} \mathbb{E}_x \left[ e^{i\xi \cdot S_n} \mid S_n \in D \right] = \frac{1}{|D|} \int_{\mathbb{R}^d} e^{i\xi \cdot w} 1_D(w) dw, \quad \xi \in \mathbb{R}^d",
    "Under Condition 4.1, for each x, the law of x+S_n conditioned on {x+S_n in D} converges weakly to the uniform law on D; uniformly in x in E.",
    STD + [C41, "implicit: hypotheses of Lemma 4.3 (finite variance, |phi|^k integrable, isotropic covariance)"],
    ["E undefined (l. 184)"], ["C10", "C12"], [],
    "Change variables, local CLT makes the density of S_n essentially constant on D.", "NO",
    "Requires local CLT; set E undefined.", "informal", ["E undefined", "Lemma 4.3 hypotheses not in Condition 4.1"])

add("C12", "Lemma 4.4 proof: uniform approximation", "PROOF_STEP", "4.1", [206, 222], None,
    r"&\leq |D| \sup_{v \in D-D} \left| j_n\left(\frac{v}{\sigma\sqrt{n}}\right) - \gamma(0) \right| ,",
    "The numerator differs from gamma(0) int e^{i xi w}1_D(w)dw by at most |D| sup_{v in D-D}|j_n(v/sigma sqrt n) - gamma(0)| -> 0.",
    [], [], ["C10"], [], "Triangle inequality and uniform local CLT.", "NO", "Local CLT.", "informal",
    ["missing absolute value on the integrand (l. 212)", "missing normalisation (sigma sqrt n)^{-d} cancelled consistently?"])

add("C13", "Lemma 4.5 (limit)", "LEMMA", "4.1", [232, 237], [239, 254],
    r"= \frac{1}{|D|} \int_D \mathbb{P}_x(J_1 \in D) dx",
    "Under Condition 4.1, lim_n P_x(S_{n+1} in D | S_1..S_n in D) = alpha := (1/|D|) int_D P_z(z+J_1 in D) dz, uniformly in x.",
    STD + [C41], ["alpha (l. 267)"], ["C11", "C15"], [],
    "Markov property; Lemma 4.4 used to say S_n given survival is asymptotically uniform.", "NO",
    "Probabilistic limit for path-conditioned random walks.", "informal",
    ["conditioning on survival of the whole path, not only on S_n in D: limit law is quasi-stationary, not uniform"])

add("C14", "Lemma 4.5 (identity of the limit)", "EQUATION", "4.1", [234, 236], None,
    r"= \frac{1}{|D|} \int_D \int_D j(x+u) du\, dx.",
    "For a symmetric pdf j and bounded open D: (1/|D|) int_D P_x(J_1 in D) dx, i.e. (1/|D|) int_D int_D j(u-x) du dx, equals (1/|D|) int_D int_D j(x+u) du dx.",
    [C41, "stated: D bounded open (l. 232)"], ["P_x(J_1 in D) := P(x+J_1 in D) = int_D j(u-x) du (l. 25 notation, consistent with alpha l. 267 and Thm 2.1)"],
    [], [], "Asserted.", "YES", "P_x(J_1 in D) read as P(x+J_1 in D); see notation.md.", "lean",
    ["j(x+u) should be j(u-x)"])

add("C15", "Lemma 4.5 proof: weak-convergence step", "PROOF_STEP", "4.1", [249, 253], None,
    r"From Lemma 4.4 the distribution of \( S_n \), conditioned on \( S_n \in D \), converges weakly to the uniform distribution on \( E \).",
    "Conditioned on the whole event {S_1..S_n in D}, E[P_{S_n}(J_{n+1} in D)] -> (1/|D|) int_D P_z(J_1 in D) dz, deduced from Lemma 4.4 (which conditions only on S_n in D).",
    [], [], ["C11"], [], "Apply Lemma 4.4 + bounded convergence.", "NO", "Probabilistic.", "informal",
    ["Lemma 4.4 conditions on {S_n in D}, the numerator conditions on the whole path"])

add("C16", "Thm 2.1 proof: (4.1) uniform bracket", "APPLICATION", "4.1", [273, 279], None,
    r"for all \( n \geq N \) and \( x \in D \). Hence, for all \( n \geq N \) and \( x \in D \)",
    "For each eps in (0,alpha) there is N with alpha-eps < P_x(S_n in D | S_1..S_{n-1} in D) < alpha+eps for all n>=N and x in D.",
    [], [], ["C13"], [], "Lemma 4.5 with uniformity in x.", "NO", "Probabilistic.", "informal",
    ["uniformity in x in D claimed only for x in E"])

add("C17", "Thm 2.1 proof: product bound on A(x,n,D)", "PROOF_STEP", "4.1", [281, 287], None,
    r"&\leq (\alpha + \varepsilon)^{n-N+1}.",
    "Chain rule: A(x,n,D) = P_x(S_1..S_{N-1} in D) prod_{k=N}^n P_x(S_k in D|...) <= (alpha+eps)^{n-N+1}.",
    [], [], ["C16"], [], "Chain rule for conditional probabilities.", "NO", "Probabilistic (trivial given C16).", "informal", [])

add("C18", "Thm 2.1 proof: series upper bound", "DERIVATION", "4.1", [289, 297], None,
    r"(\alpha + \varepsilon)^{-N+1} e^{rt(\alpha + \varepsilon - 1)} \right).",
    "For r>0, t>0, beta=alpha+eps>0, N in N: sum_{n>=N} e^{-rt}(rt)^n/n! beta^{n-N+1} <= beta^{-N+1} e^{rt(beta-1)}.",
    ["alpha + eps > 0"], [], ["C17"], [], "Extend the sum to n>=0 and sum the exponential series.", "YES", "", "lean",
    ["exponent bookkeeping beta^{n-N+1} = beta^n beta^{-N+1}"])

add("C19", "Thm 2.1 proof: limsup bound", "DERIVATION", "4.1", [299, 308], None,
    r"\limsup_{t \to \infty} \frac{\log Q_D^X(t)}{t} \leq -r(1 - \alpha) + r \varepsilon.",
    "If 0<Q(t) <= |D|(sum_{n<N} e^{-rt}(rt)^n/n! + beta^{-N+1} e^{rt(beta-1)}) for all t>0 with beta=alpha+eps>0, then limsup log Q(t)/t <= -r(1-beta).",
    ["Q_D^X(t) > 0"], [], ["C18"], [], "Polynomial times e^{-rt} is dominated by e^{rt(beta-1)}.", "YES",
    "limsup rendered as: for every delta>0, eventually log Q(t)/t <= -r(1-beta)+delta (Filter.limsup in R is junk when unbounded below).",
    "lean", [])

add("C20", "Thm 2.1 proof: series lower bound", "DERIVATION", "4.1", [363, 372], None,
    r"\geq e^{-rt} (\alpha-\varepsilon)^{-N+1} \left( e^{rt(\alpha-\varepsilon)} - \sum_{n=0}^{N-1} \frac{(rt)^n}{n!} (\alpha-\varepsilon)^n \right)",
    "For r>0, t>0, beta=alpha-eps>0, c0>=0, N: sum_{n>=N} e^{-rt}(rt)^n/n! c0 beta^{n-N+1} >= e^{-rt} beta^{-N+1}(e^{rt beta} - sum_{n<N}(rt)^n/n! beta^n) c0.",
    ["alpha - eps > 0"], ["c0 = int_D P_x(S_1..S_{N-1} in D) dx >= 0"], ["C16", "C17"], [],
    "Exponential series minus its first N terms.", "YES", "", "lean", [])

add("C21", "Thm 2.1 proof: liminf bound", "DERIVATION", "4.1", [326, 361], None,
    r"\liminf_{t \to \infty} \frac{\log Q_D^X(t)}{t} \geq -r(1-\alpha) - r\varepsilon.",
    "From Q(t) >= c e^{-rt(1-alpha+eps)} for large t: liminf log Q/t >= -r(1-alpha) - r eps, hence >= -r(1-alpha).",
    [], [], ["C20"], [], "Take logs.", "NO", "Text of this step is scrambled (OCR order); content is elementary.", "informal",
    ["needs c > 0, i.e. P_x(S_1..S_{N-1} in D) not a.e. zero"])

add("C22", "BLL bound int_D A <= int_{D*} A*", "APPLICATION", "4.3", [374, 392], None,
    r"It follows from Brascamp–Lieb–Luttinger inequality (3.4) that",
    "int_D A(x,n,D) dx <= int_{D*} A*(x,n,D*) dx by the Brascamp–Lieb–Luttinger inequality.",
    [], [], [], ["[2, Theorem 1.2] BLL"], "Write as multilinear integral of indicators and j's.", "NO", "BLL not in Mathlib.", "citation",
    ["integration domain written as R and R^{n+1} instead of R^d"])

add("C23", "Linear invariance of SHC", "PROOF_STEP", "4.3", [394, 405], None,
    r"Then, we have \(Q_D^X(t) = Q_{T(D)}^{\tilde{X}}(t)\) for all \(t>0\).",
    "For linear T with |det T| = 1 and tilde j = j o T^{-1}: Q_D^X(t) = Q_{T(D)}^{tilde X}(t).",
    [], [], ["C08"], [], "Change of variables in the jump decomposition.", "NO", "Probabilistic objects.", "informal",
    ["'tilde j = T o j' ill-typed; should be j o T^{-1}"])

add("C24", "Proposition 4.6 (2)=>(3)", "PROPOSITION", "4.3", [407, 414], [416, 447],
    r"3. \(D = a + bE\) and \(A = cE\), where \(a \in \mathbb{R}^d\), \(b,c\in \mathbb{R}\), and \(E\) is a centered ellipsoid in \(\mathbb{R}^d\).",
    "If J uniform on A, |A| < 2^d|D|, and Q_D^X(t) = Q_{D*}^{X*}(t) for some t>0, then D = a+bE, A = cE for a centered ellipsoid E (up to null sets).",
    ["hypothesis written |A| < 2^d|E| (E undefined); read as |D|"], [], ["C22", "C26", "C27", "C36"], ["[1, Cor 5.5]", "[3, Thm 1]"],
    "Termwise BLL + equality => n=1 equality => Burchard's equality case.", "NO", "Rearrangement equality cases not in Mathlib.", "informal",
    ["hypothesis on |E|", "up to measure zero"])

add("C25", "Proposition 4.6 (3)=>(1)", "PROPOSITION", "4.3", [407, 414], [449, 459],
    r"1. \(Q_D^X(t) = Q_{D^*}^{X^*}(t)\) for all \(t>0\).",
    "If D = a+bE and A = cE then Q_D^X(t) = Q_{D*}^{X*}(t) for all t>0.",
    [], [], ["C23"], [], "Linear map T sending E to a ball.", "NO", "Probabilistic objects.", "informal",
    ["T must have |det T|=1 or scaling accounted"])

add("C26", "Prop 4.6 proof: n=1 term as J(1_{-D},1_D,1_A)", "PROOF_STEP", "4.3", [425, 447], None,
    r"= \mathcal{J}(1_{-D}, 1_D, 1_A).",
    "int_D A(x,1,D) dx = int (1_A(z)/|A|)(1_{-D}*1_D)(z) dz = J(1_{-D},1_D,1_A) (up to the factor 1/|A|).",
    [], ["J(f,g,h) = int (f*g) h (l. 139)"], [], [], "Fubini and y=-x.", "NO", "Measure-theoretic; kept informal.", "informal",
    ["1/|A| factor dropped in last line"])

add("C27", "Prop 4.6 proof: radius condition", "PROOF_STEP", "4.3", [447, 447], None,
    r"is equivalent to $|A| < |2D| = 2^d |D|$",
    "With alpha = beta = radius of D*, gamma = radius of A*, |X| = omega_d rho^d: (|alpha-beta| < gamma < alpha+beta) iff |A| < 2^d |D|.",
    ["d >= 1"], ["omega_d (l. 118)"], [], [], "Monotonicity of rho^d.", "YES", "", "lean", [])

add("C28", "Proposition 4.7 (2)=>(3)", "PROPOSITION", "4.3", [463, 472], [474, 476],
    r"3. $D - D \subset A$ up to measure zero, where $D - D := \{x - y : x, y \in D\}$.",
    "If J uniform on A with |A| >= 2^d|D| and Q_D^X(t) = Q_{D*}^{X*}(t) for some t then D - D subset A up to null sets.",
    [], [], ["C26", "C29", "C36"], ["[3, Thm 1]"], "Burchard's second case.", "NO", "Rearrangement equality cases.", "informal", [])

add("C29", "Prop 4.7 proof: radius condition", "PROOF_STEP", "4.3", [476, 476], None,
    r"The condition \( |A| \geq 2^d |D| \) is equivalent to \( \gamma \geq \alpha + \beta \) in Theorem 3.1",
    "With alpha = beta = radius of D*, gamma = radius of A*: gamma >= alpha + beta iff |A| >= 2^d|D|.",
    ["d >= 1"], [], [], [], "Monotonicity of rho^d.", "YES", "", "lean", [])

add("C30", "Proposition 4.7 (3)=>(4)", "PROPOSITION", "4.3", [463, 472], [478, 507],
    r"4. $Q_D^X(t) = |D| \exp\left(-rt\left(1 - \frac{|D|}{|A|}\right)\right)$ for all $t > 0$.",
    "If D - D subset A then A(x,n,D) = (|D|/|A|)^n for x in D and Q_D^X(t) = |D| exp(-rt(1-|D|/|A|)).",
    [], [], ["C31", "C32", "C08"], [], "Each conditional survival step has probability |D|/|A|.", "NO", "Probabilistic.", "informal",
    ["WLOG x=0 and 0 in D only treats x=0", "'up to measure zero' in (3) vs pointwise use"])

add("C31", "Prop 4.7 proof: |(D-y) cap A| = |D|", "PROOF_STEP", "4.3", [490, 503], None,
    r"where we used the fact \( D-y_{k-1} \subset D-D \subset A \).",
    "If D - D subset A and y in D then |(D - y) cap A| = |D - y| = |D|.",
    [], [], [], [], "Inclusion and translation invariance.", "YES", "", "lean", [])

add("C32", "Prop 4.7 proof: exponential series (l. 506)", "EQUATION", "4.3", [505, 507], None,
    r"= \sum_{n=0}^\infty |D|\left( \frac{|D|}{|A|} \right)^n \cdot e^{-rt} \frac{(rt)^n}{n!} = |D| \exp\left( -rt \left( 1 - \frac{|D|}{|A|} \right) \right).",
    "sum_n |D| (|D|/|A|)^n e^{-rt}(rt)^n/n! = |D| exp(-rt(1-|D|/|A|)).",
    [], [], [], [], "Exponential series.", "YES", "", "lean", ["A(x,n,E) typo"])

add("C33", "Proposition 4.7 (4)=>(1)", "PROPOSITION", "4.3", [463, 472], [509, 510],
    r"By repeating the same argument for \( X^* \) and \( D^* \)",
    "If Q_D^X(t) = |D|exp(-rt(1-|D|/|A|)) then Q_{D*}^{X*} equals the same, hence (1).",
    [], [], ["C30"], [], "D* - D* subset A* since radius(A*) >= 2 radius(D*).", "NO", "Probabilistic.", "informal", [])

add("C34", "Theorem 2.3 (eigenvalue, |A| >= 2^d|D|)", "THEOREM", "2 Main results", [58, 58], [512, 516],
    r"then \( \lambda_1^X(D) \) is minimized if \( D - D \subset A \).",
    "Assuming (3.1) for X: if |A| >= 2^d|D| and D - D subset A then lambda_1^X(D) = lambda_1^{X*}(D*) (minimal); hence balls are not unique minimizers.",
    ["stated: spectral representation (3.1)"], [], ["C28", "C30", "C33", "C07"], ["[1, Cor 5.5]"],
    "SHC maximal => eigenvalue minimal via (3.2).", "NO", "Eigenvalues of killed processes.", "informal", [])

add("C35", "Theorem 2.3 (equivalence lists)", "THEOREM", "2 Main results", [54, 56], [514, 514],
    r"If \( |A| < 2^d|D| \), then the followings are equivalent:",
    "The lists of equivalent conditions are missing from the statement; presumably those of Propositions 4.6 and 4.7.",
    [], [], ["C24", "C25", "C28", "C30", "C33"], [], "Propositions 4.6, 4.7.", "NO", "The equivalent conditions are not stated in the text.", "informal", [])

add("C36", "Theorem 3.1 (Burchard)", "THEOREM", "3 Preliminaries", [144, 157], None,
    r"if and only if, up to sets of measure zero,",
    "Burchard's characterisation of equality in Riesz for indicator functions.",
    [], [], [], ["[3, Theorem 1]"], "Citation.", "NO", "Not in Mathlib.", "citation", ["c = a+b vs sign conventions"])

add("C37", "p(t,x) is the pdf of X_t", "EQUATION", "4.1", [161, 168], None,
    r"is the probability density function for \( X_t \).",
    "p(t,x) = sum_{n>=0} e^{-rt}(rt)^n/n! j^{*n}(x) is the probability density function of X_t.",
    [C41], [], [], [], "Condition on N_t.", "NO", "j^{otimes 0} undefined as a function; probabilistic.", "informal",
    ["X_t has an atom of mass e^{-rt} at 0, so no density"])

add("C38", "Theorem 2.3 (eigenvalue, |A| < 2^d|D|)", "THEOREM", "2 Main results", [58, 58], [512, 516],
    r"is minimized if \( D = a + \alpha\mathcal{E} \) and \( A = \gamma\mathcal{E} \)",
    "Assuming (3.1): if |A| < 2^d|D|, D = a+alpha E and A = gamma E then lambda_1^X(D) is minimal.",
    ["stated: (3.1)"], [], ["C25", "C07"], [], "Proposition 4.6 + (3.2).", "NO", "Eigenvalues of killed processes.", "informal", [])

out = {"claims": C, "coverage_notes": ["Theorem 2.3 truncated_suspect: the regex runs past l. 58 into Section 3 prose; the statement is ll. 54-58 (C35, C34, C38), whose equivalence lists are absent from the manuscript itself.", "Theorem 3.1 truncated_suspect: the statement ends at l. 157 (C36); following text is Section 4 intro.", "Corollary 2.2 proof partial: the proof is the single line 50; ll. 51-53 are discussion.", "Theorem 2.3 proof partial: proof is ll. 514-516; ll. 518-527 are acknowledgments and addresses."]}
p = pathlib.Path(__file__).with_name("claims.json")
p.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(C))
