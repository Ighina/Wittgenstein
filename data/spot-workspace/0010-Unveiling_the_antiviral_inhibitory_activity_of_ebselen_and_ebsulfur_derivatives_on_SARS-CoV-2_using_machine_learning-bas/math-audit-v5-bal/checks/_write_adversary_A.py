# -*- coding: utf-8 -*-
"""Writes audit/adversary_A.json and asserts every exact_quote is a
character-for-character substring of paper.md."""
import io, json, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAPER = os.path.join(os.path.dirname(BASE), "paper.md")
OUT = os.path.join(BASE, "audit", "adversary_A.json")

EQ4 = (r"R^2 = \frac{\sum_{i=1}^n (y_{pred.} - \overline{y})^2}"
       r"{\sum_{i=1}^n (y_{exp.} - \overline{y})^2}")

reviews = [
{
 "claim_id": "C01",
 "outcome": "COUNTEREXAMPLE",
 "error_detected": True,
 "confidence": 0.88,
 "severity": "critical",
 "category": "Cross-statement inconsistency",
 "defect_location": "Data set and descriptor generation, Eq. (1) (l. 27)",
 "exact_quote": "pIC\u2085\u2080 = (1 / IC\u2085\u2080 (M))",
 "evidence": (
  "Eq. (1) defines the modelling response as $pIC_{50} = 1/IC_{50}(\\mathrm{M})$. "
  "The conventional conversion is $pIC_{50} = -\\log_{10} IC_{50}(\\mathrm{M}) "
  "= \\log_{10}(1/IC_{50}(\\mathrm{M}))$; Eq. (1) has lost the logarithm. That is "
  "not merely a convention clash: the scale Eq. (1) produces is incompatible with "
  "every downstream use of $pIC_{50}$ **inside this paper**.\n\n"
  "Internal evidence: Eq. (6) (l. 116) predicts $pIC_{50}$ as an intercept $2.897$ "
  "plus five descriptor terms; the paper states its residuals are 'less than 1' "
  "(l. 112) and reports RMSE values $0.16, 0.56, 0.14, 0.18, 0.10, 0.09, 0.05$ on "
  "that same variable (ll. 112-114, 122, 152, abstract l. 7). So the response "
  "variable has values of order $1$-$10$ and spread of order $1$.\n\n"
  "```\n"
  "      IC50 |     Eq.(1) 1/IC50(M) |   -log10(IC50/M)\n"
  "    100 nM |                1e+07 |             7.00\n"
  "      1 uM |                1e+06 |             6.00\n"
  "    100 uM |                1e+04 |             4.00\n"
  "\n"
  "Eq.(1) returns  2.897  <=>  IC50 = 0.3452 M = 345.2 mM\n"
  "Eq.(6) output over plausible descriptor ranges: 4.283 .. 10.889\n"
  "Eq.(1) output over the whole nM-mM IC50 range:  1e3 .. 1e9\n"
  "```\n\n"
  "For Eq. (1) to return a number on the Eq.-(6) scale the $IC_{50}$ would have to "
  "be $\\approx 0.35\\,\\mathrm{M}$, i.e. 345 mM - physically impossible for "
  "compounds the paper assays at $\\le 100\\,\\mu\\mathrm{M}$ (l. 79) against a "
  "positive control at 100 nM (l. 98) and calls 'potent inhibitors'. "
  "A residual of $<1$ on a variable whose true values would be $\\sim 10^{6}$ is "
  "also self-refuting. Only $-\\log_{10} IC_{50}(\\mathrm{M})$ (3 to 9) is "
  "compatible with Eq. (6), with 'residue values less than 1', and with the "
  "reported RMSEs. Secondary: $1/IC_{50}$ carries units $\\mathrm{M}^{-1}$ while "
  "Eq. (6) returns a dimensionless sum, so Eq. (1) is not even "
  "dimensionally consistent with its own use."),
 "missing_hypothesis": None,
 "stated_elsewhere": None,
 "counterexample": (
  "Take the paper's own numbers. A 1 \u00b5M inhibitor: Eq. (1) gives "
  "pIC50 = 1/10^-6 = 1.0e6, whereas Eq. (6) can only output values in the range "
  "4.3-10.9 and the paper claims residuals < 1 and RMSE 0.16 on the training set. "
  "Eq. (1) would require IC50 = 0.345 M to reproduce even the bare intercept 2.897."),
 "checks": ["checks/C01_pic50_scale.py"],
 "passes": {
  "restate": "For each of the 27 compounds, pIC50 := 1/IC50 with IC50 in molar; "
             "this pIC50 is the response variable of Fig. 2, Eq. (6), Figs. 3-5 "
             "and Table S8, and the variable on which all reported R2 and RMSE "
             "are computed.",
  "attack": "Scale/units attack rather than a logical one, since a definition "
            "cannot be false in isolation. Evaluated Eq. (1) over the whole "
            "nM-mM IC50 range and compared with the range Eq. (6) can output and "
            "with the stated residual/RMSE magnitudes; the two scales are "
            "disjoint by 5-9 orders of magnitude (script output above). "
            "Checked the charitable reading that pIC50 is simply the paper's own "
            "reciprocal variable: it is refuted by Eq. (6) and by 'residue "
            "values less than 1'.",
  "proof_steps": "No proof is given. Eq. (1) asserted | WRONG (omits log10; "
                 "incompatible with the scale used downstream). "
                 "'IC50 was then converted into pIC50 using Eq. (1)' | WRONG as "
                 "a description of what was actually done, since the numbers "
                 "reported elsewhere cannot come from Eq. (1).",
  "hypothesis_ledger": "Used: IC50 > 0 (never stated; needed for 1/IC50 and for "
                       "log10). Stated: IC50 in molar units (l. 27) - this "
                       "hypothesis is used, and it is precisely what makes the "
                       "magnitude mismatch unavoidable. Unstated fact the paper "
                       "relies on: that the resulting variable is on a log scale "
                       "of order 3-9 (needed by Eq. (6), by the <1 residuals, "
                       "and by the 0.6 R2 threshold).",
  "cross_statement": "Eq. (1) vs Eq. (6) (l. 116), vs 'residue values less than "
                     "1' (l. 112), vs RMSE 0.09-0.56 (ll. 112-114, 122, 152, "
                     "abstract): inconsistent. Eq. (1) vs C06 (RMSE): RMSE is "
                     "scale-dependent, so under Eq. (1) an RMSE of 0.16 on a "
                     "variable of magnitude 1e6 would be an absurd claim of "
                     "7-digit accuracy."},
 "alternate_readings": [
  "Reading A (the paper means the standard conversion and dropped the log): the "
  "equation as printed is wrong; everything else in the paper is consistent. This "
  "is the charitable reading and still yields the finding.",
  "Reading B (pIC50 really is the reciprocal, as printed): then Eq. (6), the "
  "'residue values less than 1' claim and all RMSE values are impossible, so the "
  "defect is larger, not smaller.",
  "Reading C (IC50 in \u00b5M rather than M, contrary to the '(M)' annotation): "
  "1/IC50(\u00b5M) would be of order 0.1-10, closer to the Eq. (6) scale, but it "
  "contradicts the explicit '(M)' in Eq. (1) and would make Fig. 2's conversion a "
  "reciprocal rather than the log scale the acceptance criteria assume."],
 "prover_hint": "unclear",
 "prover_note": "Lean cannot refute a definition; the checkable content is the "
                "arithmetic scale mismatch, already settled in "
                "checks/C01_pic50_scale.py - formalise at most "
                "'1/ic50 \u2260 -logb 10 ic50 for ic50 in the \u00b5M range'.",
 "new_claim_suggested": None
},
{
 "claim_id": "C02",
 "outcome": "NO_DEFECT_FOUND",
 "error_detected": False,
 "confidence": 0.90,
 "severity": None,
 "category": None,
 "defect_location": None,
 "exact_quote": None,
 "evidence": (
  "Eq. (2), $r = C_{(x,y)}/\\sqrt{V_x V_y}$, is the standard Pearson correlation "
  "coefficient, and the asserted extreme values $\\pm 1$ / $0$ are correct. "
  "Boundedness is Cauchy-Schwarz for the centred vectors. Searched for a "
  "violation exhaustively and at random:\n\n"
  "```\n"
  "C02: exhaustive grids (n<=4, entries -2..2) + 200000 random samples\n"
  "     max |r| found = 1.0000000000000002;  violations of |r|<=1: 0\n"
  "C02: n=3 symbolic Vx*Vy - C(x,y)^2 factored = "
  "(x1*y2 - x1*y3 - x2*y1 + x2*y3 + x3*y1 - x3*y2)**2/27\n"
  "```\n\n"
  "The only value above 1 is $1+2\\cdot 10^{-16}$, pure floating-point noise; the "
  "symbolic factorisation shows $V_xV_y - C_{(x,y)}^2$ is a perfect square for "
  "$n=3$, so $|r|\\le 1$ holds exactly. Both the covariance and the two variances "
  "must use the same $1/n$ (or the same $1/(n-1)$) convention, and they cancel in "
  "the ratio either way, so the paper's silence on the convention is harmless."),
 "missing_hypothesis": None,
 "stated_elsewhere": None,
 "counterexample": None,
 "checks": ["checks/C02_C03_C06_sanity.py"],
 "passes": {
  "restate": "For paired finite samples x, y of common length n >= 1 with "
             "V_x > 0 and V_y > 0, r := C(x,y)/sqrt(V_x V_y) satisfies "
             "-1 <= r <= 1, with |r| = 1 iff y is an affine function of x and "
             "r = 0 iff the centred vectors are orthogonal (no *linear* "
             "association).",
  "attack": "Tried V_x = 0 (constant descriptor): r is then 0/0, undefined; the "
            "paper never excludes it, but no claim of the paper is false on that "
            "instance, and in Lean the x/0 = 0 convention makes r = 0, which is "
            "harmless. Tried n = 1 (r undefined, same remark), antithetical "
            "samples (r = -1, as asserted), and the exhaustive/random search "
            "above for |r| > 1 - nothing.",
  "proof_steps": "No proof given; the single inferential step is 'the formula "
                 "has extremes \u00b11 and 0' | OK (Cauchy-Schwarz, verified "
                 "symbolically for n=3 and numerically up to n=8).",
  "hypothesis_ledger": "Needed and unstated: V_x, V_y > 0 (else r is 0/0) and "
                       "n >= 1. Neither is load-bearing for any assertion the "
                       "paper makes, so this is a note for the formaliser, not a "
                       "MISSING_HYPOTHESIS finding: the Lean statement should "
                       "carry 0 < var x and 0 < var y.",
  "cross_statement": "Consistent with the operative use at l. 118 ('The "
                     "correlation matrix between the two descriptors is less "
                     "than 0.7'), which presupposes |r| <= 1 - exactly what holds."},
 "alternate_readings": [
  "'a coefficient of 0.0 shows no correlation' read as 'no dependence at all' "
  "would be false (uncorrelated but dependent samples exist), but the sentence "
  "opens with 'the degree of linear correlation between two descriptors', so the "
  "linear reading is the paper's own and is correct; the uncharitable reading is "
  "not a finding.",
  "'1.0 or -1.0 indicates that two variables are highly correlated' is weaker "
  "than the truth (perfectly affinely related), i.e. an understatement, not an "
  "error."],
 "prover_hint": "prove",
 "prover_note": "Prove |corr x y| <= 1 from Cauchy-Schwarz "
                "(Finset.inner_mul_le_norm_mul_norm / "
                "Finset.sum_mul_sq_le_sq_mul_sq) under 0 < var x, 0 < var y.",
 "new_claim_suggested": None
},
{
 "claim_id": "C03",
 "outcome": "NO_DEFECT_FOUND",
 "error_detected": False,
 "confidence": 0.80,
 "severity": None,
 "category": None,
 "defect_location": None,
 "exact_quote": None,
 "evidence": (
  "Eq. (3), $VIF = 1/(1-R^2)$, is the textbook variance inflation factor, and the "
  "properties the paper relies on hold on the admissible range:\n\n"
  "```\n"
  "C03: R2 -> VIF\n"
  "     0->1, 0.1->1.111, 0.3->1.429, 0.49->1.961, 0.7->3.333, 0.9->10, "
  "0.99->100, 0.999->1000\n"
  "     VIF >= 1 on all: True; VIF=1 iff R2=0: True\n"
  "     d/dR2 1/(1-R2) = (R2 - 1)**(-2) > 0 on [0,1)\n"
  "```\n\n"
  "So $VIF \\ge 1$, strictly increasing in $R^2$, $=1$ iff $R^2 = 0$, and the "
  "operative threshold $VIF < 10$ (l. 118) is exactly $R^2 < 0.9$ - the standard "
  "cut-off. Two weaknesses are real but do not make Eq. (3) false. (i) "
  "'indicating statistical significance' is a non-sequitur: VIF is a collinearity "
  "diagnostic, not a significance test. That is a prose imprecision about an "
  "undefined notion, not a checkable mathematical falsehood. (ii) The paper never "
  "says which $R^2$ enters Eq. (3); the only $R^2$ it defines is the model $R^2$ "
  "of Eq. (4). Under the standard reading (auxiliary regression of one descriptor "
  "on the others) Eq. (3) is correct, and I take that reading. Note for the "
  "record that under the literal reading - Eq. (4)'s quantity, which C05 shows "
  "can exceed 1 - Eq. (3) would return negative VIFs: "
  "`Eq.(4) value 5 -> VIF = -0.25 (negative!)`. That is a defect of Eq. (4)/the "
  "paper's notation, reported under C04/C05, not of Eq. (3) itself."),
 "missing_hypothesis": None,
 "stated_elsewhere": None,
 "counterexample": None,
 "checks": ["checks/C02_C03_C06_sanity.py"],
 "passes": {
  "restate": "For a descriptor whose auxiliary regression on the remaining "
             "descriptors has coefficient of determination R^2 with "
             "0 <= R^2 < 1, VIF := 1/(1-R^2); then VIF >= 1, VIF = 1 iff "
             "R^2 = 0, VIF is strictly increasing in R^2, and VIF < 10 iff "
             "R^2 < 0.9.",
  "attack": "Boundary R^2 = 1 (exact collinearity): Eq. (3) is then 1/0, "
            "undefined - the paper does not exclude it, but it makes no claim "
            "that is false there, and a Lean statement must carry R2 < 1 (Lean's "
            "1/0 = 0 would otherwise report VIF = 0 for perfect collinearity, "
            "the opposite of the truth). Negative R^2 is impossible for an "
            "auxiliary OLS regression with intercept. Endpoint R^2 = 0.9 maps "
            "exactly to the stated threshold 10, consistent.",
  "proof_steps": "No proof given. 'VIF indicates collinearity' | OK. "
                 "'indicating statistical significance' | WRONG as a statement "
                 "about VIF, but it is prose about an undefined term and nothing "
                 "downstream uses it (l. 118 and l. 120 use VIF only as a "
                 "collinearity diagnostic), so it is not load-bearing. "
                 "Eq. (3) itself | OK.",
  "hypothesis_ledger": "Needed and unstated: 0 <= R^2 < 1 and the identity of "
                       "the regression whose R^2 is meant. The second is a "
                       "genuine omission; since the standard reading makes the "
                       "formula correct, it is a notation gap, not a false "
                       "statement. Both go to the formaliser.",
  "cross_statement": "Symbol clash with Eq. (4): the paper writes R^2 for two "
                     "different regressions. Combined with C05 (Eq. (4) can "
                     "exceed 1) the literal reading of Eq. (3) would give "
                     "negative VIF, so the clash is not innocuous - but the "
                     "fault lies in Eq. (4)'s definition, which C04/C05 flag."},
 "alternate_readings": [
  "R^2 = auxiliary descriptor-on-descriptors regression (standard): Eq. (3) is "
  "correct and the <10 threshold is the usual one. Claim survives.",
  "R^2 = the model R^2 of Eq. (4): Eq. (3) becomes meaningless (and can go "
  "negative, since Eq. (4) is unbounded above). This reading is uncharitable and "
  "contradicted by the use at l. 118, where a VIF is reported per descriptor."],
 "prover_hint": "prove",
 "prover_note": "Prove 1 <= 1/(1-R2), strict monotonicity, and 1/(1-R2) = 1 "
                "<-> R2 = 0 under hypotheses 0 <= R2 and R2 < 1.",
 "new_claim_suggested": None
},
{
 "claim_id": "C04",
 "outcome": "COUNTEREXAMPLE",
 "error_detected": True,
 "confidence": 0.93,
 "severity": "critical",
 "category": "Counterexample",
 "defect_location": "Model evaluation statistical terms, Eq. (4) (l. 68)",
 "exact_quote": EQ4,
 "evidence": (
  "Eq. (4) is the *explained-variance ratio* "
  "$\\sum (y_{pred,i}-\\bar y)^2 / \\sum (y_{exp,i}-\\bar y)^2$, not the "
  "coefficient of determination "
  "$R^2 = 1 - \\sum (y_{exp,i}-y_{pred,i})^2/\\sum (y_{exp,i}-\\bar y)^2$. The two "
  "agree only when the predictions satisfy the OLS orthogonality decomposition "
  "$\\sum (y_{pred}-\\bar y)^2 + \\sum (y_{exp}-y_{pred})^2 = \\sum (y_{exp}-\\bar y)^2$, "
  "i.e. in-sample for a least-squares fit with intercept. Exact rational "
  "arithmetic (checks/C04_C05_r2_eq4.py):\n\n"
  "```\n"
  "A. n=2, predictions = data mirrored about ybar (perfect ANTI-correlation)\n"
  "   y_exp=['0', '1']  y_pred=['1', '0']\n"
  "   Eq.(4) = 1 = 1.000000   R2_std = -3 = -3.000000   RMSE = 1.0000\n"
  "   agree = False    Eq.(4) in [0,1] = True\n"
  "\n"
  "C. n=3, constant bias shift y_pred = y_exp + 10\n"
  "   y_exp=['0', '1', '2']  y_pred=['10', '11', '12']\n"
  "   Eq.(4) = 151 = 151.000000   R2_std = -149 = -149.000000   RMSE = 10.0000\n"
  "\n"
  "F. n=4, in-sample OLS fit of y on x (the only regime where they agree)\n"
  "   Eq.(4) = 121/175 = 0.691429   R2_std = 121/175 = 0.691429   agree = True\n"
  "```\n\n"
  "Case A is decisive and needs no hypothesis the paper excludes: predictions "
  "exactly *anti*-correlated with the data score a perfect Eq.-(4) value of 1 "
  "while the true coefficient of determination is $-3$ and the RMSE equals the "
  "whole spread of the data. Case C shows the formula is blind to bias: a "
  "prediction vector off by a constant $+10$ scores 151. Case F confirms the "
  "agreement is a theorem only for in-sample OLS. The paper applies the symbol "
  "$R^2$ of Eq. (4) to RF and ANN models (ll. 122, 140) and compares it against "
  "the acceptance threshold 0.6, i.e. outside the only regime in which Eq. (4) is "
  "the coefficient of determination; the hypothesis that makes it legitimate is "
  "stated nowhere in the manuscript."),
 "missing_hypothesis": (
  "The predictions must come from an in-sample least-squares fit with intercept, "
  "so that \u2211(y_pred - \u0233)\u00b2 + \u2211(y_exp - y_pred)\u00b2 = "
  "\u2211(y_exp - \u0233)\u00b2 (ANOVA orthogonality). Without it Eq. (4) is not "
  "the coefficient of determination."),
 "stated_elsewhere": (
  "No. The manuscript never states any orthogonality or OLS hypothesis, and it "
  "applies Eq. (4)'s R\u00b2 to the non-OLS RF and ANN models (ll. 122, 140) and "
  "to the abstract's model comparison (l. 7)."),
 "counterexample": (
  "n = 2, \u0233 = mean(y_exp) = 1/2, y_exp = (0, 1), y_pred = (1, 0). "
  "Eq. (4) = (1/4 + 1/4)/(1/4 + 1/4) = 1, suggesting a perfect model, while the "
  "coefficient of determination is 1 - 2/(1/2) = -3 and RMSE = 1. Second witness: "
  "y_exp = (0,1,2), y_pred = y_exp + 10 gives Eq. (4) = 151 versus R\u00b2 = -149."),
 "checks": ["checks/C04_C05_r2_eq4.py"],
 "passes": {
  "restate": "For n >= 1, y_exp, y_pred in R^n with \u0233 = mean(y_exp) and "
             "\u2211(y_exp - \u0233)\u00b2 > 0, the paper asserts that "
             "R\u00b2 := \u2211(y_pred - \u0233)\u00b2 / \u2211(y_exp - \u0233)\u00b2 "
             "is 'a measure of the fit model's quality' with threshold 0.6 - i.e. "
             "that it is the coefficient of determination of the model, which it "
             "then reports for MLR, RF and ANN.",
  "attack": "Direct counterexample search over small exact-rational instances. "
            "n = 2 with mirrored predictions breaks the identity while satisfying "
            "every hypothesis the paper states or implies (n >= 1, positive total "
            "sum of squares, \u0233 = mean of y_exp). Checked the witness twice "
            "against the hypothesis ledger. Also confirmed the two expressions do "
            "agree for a genuine in-sample OLS fit (case F), which locates the "
            "defect precisely: a missing hypothesis plus a false general claim.",
  "proof_steps": "No proof given. Step 1: 'R\u00b2 is a measure of the fit "
                 "model's quality' | OK as a description of the coefficient of "
                 "determination. Step 2: Eq. (4) presented as that R\u00b2 | "
                 "WRONG (counterexample A). Step 3 (ll. 112-122, 140): Eq. (4) "
                 "applied to RF/ANN predictions and compared with 0.6 | WRONG, "
                 "it inherits step 2 and additionally leaves the OLS regime.",
  "hypothesis_ledger": "Stated hypotheses: none beyond the notation. Implicitly "
                       "needed: n >= 1; \u2211(y_exp-\u0233)\u00b2 > 0 "
                       "(denominator); \u0233 = mean(y_exp) (the paper says only "
                       "'the mean values'). Used but never stated and not "
                       "derivable: OLS in-sample orthogonality. The statement is "
                       "false without it, so the formula as printed is wrong.",
  "cross_statement": "Eq. (4) vs Eq. (3): both call their argument R\u00b2 though "
                     "they are different regressions; since Eq. (4) can exceed 1, "
                     "substituting it into Eq. (3) yields a negative VIF. Eq. (4) "
                     "vs the 0.6 criterion (l. 65) and the reported values 0.69, "
                     "0.82, 0.83, 0.89, 0.92: those are consistent with the "
                     "standard R\u00b2, not with the unbounded Eq.-(4) quantity "
                     "(see C05). Eq. (4) vs Eq. (5): RMSE and Eq. (4) are "
                     "decoupled - case A has Eq. (4) = 1 with maximal RMSE - so "
                     "the paper's practice of reading them together as "
                     "corroborating evidence is unsound under its own definition."},
 "alternate_readings": [
  "Reading A (Eq. (4) is intended as the coefficient of determination, the "
  "universal meaning of R\u00b2 in QSAR and the meaning its 0.6 threshold "
  "presupposes): the printed formula is wrong except for in-sample OLS. This is "
  "the reading taken.",
  "Reading B (Eq. (4) defines the paper's own ad-hoc quality index, no claim of "
  "agreement with R\u00b2): then the formula cannot be false, but it is unbounded "
  "above and blind to bias and to sign, so the 0.6 acceptance criterion and the "
  "reported values become meaningless - the defect simply moves to C05, which is "
  "also refuted. No reading saves both C04 and C05.",
  "Reading C (\u0233 = mean of y_pred rather than of y_exp): Eq. (4) moves "
  "further from R\u00b2 still (it then fails even for exact predictions "
  "y_pred = y_exp only by accident), so the finding is unaffected."],
 "prover_hint": "refute",
 "prover_note": "Refute with the explicit witness n = 2, y_exp = (0,1), "
                "y_pred = (1,0): Eq. (4) = 1 but 1 - SSres/SStot = -3; `norm_num` "
                "on Fin 2 sums after `decide`-free unfolding.",
 "new_claim_suggested": None
},
{
 "claim_id": "C05",
 "outcome": "COUNTEREXAMPLE",
 "error_detected": True,
 "confidence": 0.92,
 "severity": "minor",
 "category": "Counterexample",
 "defect_location": "Model evaluation statistical terms, l. 65 together with "
                    "Eq. (4) (l. 68)",
 "exact_quote": ("with R-Squared (R\u00b2) being a measure of the fit model's "
                 "quality, which should be greater than 0.6"),
 "evidence": (
  "The quantity of Eq. (4) is non-negative (a ratio of sums of squares with "
  "positive denominator) but it is **not bounded above by 1**, so 'greater than "
  "0.6' is not a quality criterion for it: a model can satisfy the criterion with "
  "arbitrarily bad predictions, and can score far above 1. Exact rational "
  "witnesses (checks/C04_C05_r2_eq4.py):\n\n"
  "```\n"
  "B. n=2, over-dispersed predictions -> Eq.(4) > 1\n"
  "   y_exp=['0', '1']  y_pred=['0', '2']\n"
  "   Eq.(4) = 5 = 5.000000   R2_std = -1 = -1.000000   RMSE = 0.7071\n"
  "   Eq.(4) in [0,1] = False\n"
  "\n"
  "C. n=3, constant bias shift y_pred = y_exp + 10\n"
  "   Eq.(4) = 151 = 151.000000   R2_std = -149   RMSE = 10.0000\n"
  "```\n\n"
  "Witness B satisfies every hypothesis the paper states or implies "
  "($n \\ge 1$, $\\sum (y_{exp}-\\bar y)^2 = 1/2 > 0$, $\\bar y$ = mean of "
  "$y_{exp}$) and gives $5 \\not\\in [0,1]$. Scaling $y_{pred}$ by $t$ about "
  "$\\bar y$ scales Eq. (4) by $t^2$, so the quantity is unbounded. Conversely "
  "case A of the same script gives Eq. (4) $= 1 > 0.6$ for predictions perfectly "
  "anti-correlated with the data, so passing the threshold carries no information "
  "about accuracy. Note also that the reported values 0.69-0.92 all lie in "
  "$[0,1]$, consistent with the standard $R^2$ returned by the software rather "
  "than with the printed Eq. (4) - the same root defect flagged at C04 "
  "(reported there as critical; kept minor here to avoid double counting)."),
 "missing_hypothesis": None,
 "stated_elsewhere": None,
 "counterexample": (
  "n = 2, y_exp = (0, 1), \u0233 = 1/2, y_pred = (0, 2): "
  "Eq. (4) = (1/4 + 9/4)/(1/4 + 1/4) = 5 > 1. Non-negativity holds, the upper "
  "bound 1 fails. Replacing y_pred by (0, 1 + t) makes Eq. (4) grow without "
  "bound."),
 "checks": ["checks/C04_C05_r2_eq4.py"],
 "passes": {
  "restate": "For all n >= 1 and all y_exp, y_pred with "
             "\u2211(y_exp - \u0233)\u00b2 > 0 and \u0233 = mean(y_exp), the "
             "value of Eq. (4) lies in [0,1] - the implicit content of treating "
             "it as a quality measure with threshold 0.6 and of reporting values "
             "0.69, 0.82, 0.83, 0.89, 0.92 for it.",
  "attack": "Split the claim. Lower bound 0: true and trivial (ratio of sums of "
            "squares, positive denominator) - verified on all small instances. "
            "Upper bound 1: refuted by over-dispersed predictions; the witness "
            "was re-checked against each hypothesis. Threshold usefulness: "
            "refuted separately by case A (Eq. (4) = 1 with worst-possible "
            "anti-correlated predictions) and case D (Eq. (4) = 0 for "
            "y_pred \u2261 \u0233, which is also what the standard R\u00b2 gives, "
            "so only the upper half of the range is defective).",
  "proof_steps": "No proof given. 'R\u00b2 ... should be greater than 0.6' | "
                 "WRONG as applied to Eq. (4): the quantity is unbounded above "
                 "and insensitive to bias and sign, so the inequality is not a "
                 "quality test. The convention 0.6 is itself correct for the "
                 "standard R\u00b2.",
  "hypothesis_ledger": "n >= 1 (needed, unstated); denominator > 0 (needed, "
                       "unstated); \u0233 = mean(y_exp) (assumed, the paper says "
                       "only 'the mean values'). No extra hypothesis short of "
                       "full OLS orthogonality restores the [0,1] bound, and the "
                       "paper applies the criterion to RF and ANN, so this is not "
                       "a MISSING_HYPOTHESIS repair.",
  "cross_statement": "Depends on C04 and shares its root cause. Feeds C03: an "
                     "Eq.-(4) value above 1 would make VIF = 1/(1-R\u00b2) "
                     "negative, confirming that the two R\u00b2 symbols cannot be "
                     "the same object. The reported numbers (all in [0,1], l. 7, "
                     "ll. 112-122, 140, 152) are themselves evidence that the "
                     "computed quantity was not Eq. (4)."},
 "alternate_readings": [
  "If \u0233 is read as the mean of y_pred, the numerator becomes the variance of "
  "the predictions about their own mean; the ratio is still unbounded above "
  "(scale y_pred by t), so the refutation stands.",
  "If the claim is weakened to 'Eq. (4) >= 0' it is true; only the upper bound "
  "and the threshold interpretation fail."],
 "prover_hint": "refute",
 "prover_note": "Refute the upper bound with n = 2, y_exp = (0,1), "
                "y_pred = (0,2) giving 5; keep the proved half "
                "(0 <= Eq. (4)) as a separate lemma.",
 "new_claim_suggested": None
},
{
 "claim_id": "C06",
 "outcome": "NO_DEFECT_FOUND",
 "error_detected": False,
 "confidence": 0.91,
 "severity": None,
 "category": None,
 "defect_location": None,
 "exact_quote": None,
 "evidence": (
  "Eq. (5), $RMSE = \\sqrt{\\sum_{i=1}^n (y_{exp,i}-y_{pred,i})^2/n}$, is the "
  "standard root-mean-square error, and each property the paper leans on is true "
  "for $n \\ge 1$: non-negativity, vanishing exactly at exact prediction, and "
  "monotonicity in each residual. Exhaustive check over all integer vectors with "
  "entries in $[-2,2]$ for $n \\le 3$:\n\n"
  "```\n"
  "C06: exhaustive n<=3 over -2..2: negative RMSE 0, RMSE=0 with "
  "y_pred != y_exp 0, exact fit with RMSE!=0 0\n"
  "     monotone in each |residual|: True\n"
  "```\n\n"
  "No counterexample exists: the radicand is a sum of squares over a positive $n$, "
  "and it vanishes iff every residual does. 'A lower RMSE indicates better "
  "prediction quality, ideally closer to zero' is therefore correct. Two remarks "
  "that are not findings: $n = 0$ is excluded by context (21 training / 6 test "
  "compounds, l. 112) and must be carried as $0 < n$ in Lean, where $x/0 = 0$ "
  "would otherwise return RMSE $= 0$ for the empty set; and RMSE is "
  "scale-dependent, so the reported values 0.09-0.56 are only interpretable once "
  "the response scale is fixed - which is exactly what C01's defect leaves "
  "unsettled. That is a consequence of the Eq. (1) error, not an error in Eq. (5)."),
 "missing_hypothesis": None,
 "stated_elsewhere": None,
 "counterexample": None,
 "checks": ["checks/C02_C03_C06_sanity.py"],
 "passes": {
  "restate": "For n >= 1 and y_exp, y_pred in R^n, "
             "RMSE := sqrt((\u2211(y_exp,i - y_pred,i)\u00b2)/n); then "
             "RMSE >= 0, RMSE = 0 iff y_pred = y_exp, and RMSE is non-decreasing "
             "in each |y_exp,i - y_pred,i|.",
  "attack": "n = 0 (vacuous in the paper's setting; a Lean artefact only), all "
            "residuals equal, one huge residual (RMSE grows like "
            "|residual|/sqrt(n), correct), sign flips of residuals (no effect, "
            "correct since the formula squares them). Exhaustive small-integer "
            "sweep found no negative value, no false zero and no missed zero.",
  "proof_steps": "No proof given. 'square root of the average squared errors' | "
                 "OK, matches Eq. (5). 'A lower RMSE indicates better prediction "
                 "quality, ideally closer to zero' | OK (monotone, zero iff "
                 "exact).",
  "hypothesis_ledger": "Only n >= 1 is needed and it is unstated; supplied by "
                       "the data-set description at l. 112. Nothing the proof or "
                       "statement uses is unstated beyond that.",
  "cross_statement": "Consistent with C04/C05: RMSE and Eq. (4) are independent "
                     "measures (case A of the C04 script has Eq. (4) = 1 with "
                     "RMSE equal to the data spread), so the paper's habit of "
                     "citing them as mutually confirming is unsound - but the "
                     "fault is Eq. (4)'s, flagged at C04. Depends on C01 for the "
                     "scale on which the reported RMSEs are read."},
 "alternate_readings": [
  "Dividing by n - 1 instead of n (some authors' 'RMSE') would change the value "
  "but none of the asserted properties; the paper writes n, which is the standard "
  "RMSE.",
  "'the average squared errors' could be read as the mean over compounds or over "
  "replicates; only the first is consistent with the displayed formula and it is "
  "the one taken."],
 "prover_hint": "prove",
 "prover_note": "Prove 0 <= rmse and rmse = 0 <-> \u2200 i, yexp i = ypred i "
                "under 0 < n via Real.sqrt_nonneg, Real.sqrt_eq_zero' and "
                "Finset.sum_eq_zero_iff_of_nonneg.",
 "new_claim_suggested": None
},
{
 "claim_id": "C07",
 "outcome": "PROOF_DEFECT",
 "error_detected": True,
 "confidence": 0.74,
 "severity": "minor",
 "category": "Cross-statement inconsistency",
 "defect_location": "Descriptor selection, l. 33 (third and fourth sentences of "
                    "the Gini-importance paragraph)",
 "exact_quote": ("Gini importance varies between 0 and 1, with 0 representing "
                 "the lowest and best possible importance. A higher Gini "
                 "importance indicates greater."),
 "evidence": (
  "Within four consecutive sentences the paper asserts both directions of the same "
  "ordering. (i) 'The features with the highest Gini importance values indicate "
  "that compound structures significantly impact potency and bioactivity'; "
  "(ii) Gini importance is 'applied to select the crucial features of the RF and "
  "ANN models', and l. 120 confirms the four descriptors actually kept are the "
  "high-importance ones; (iii) yet '0 representing the lowest and best possible "
  "importance'. If 0 were the best possible value, the features to keep would be "
  "those with importance near 0, contradicting (i), (ii) and the paper's own "
  "selection at l. 120. The two statements cannot both hold: for any feature with "
  "importance $g_1 = 0$ and any with $g_2 > 0$, sentence (iii) ranks $g_1$ best "
  "while sentences (i)-(ii) rank $g_2$ above it.\n\n"
  "The likely origin is a conflation of Gini *importance* (mean decrease in "
  "impurity; larger = more informative) with Gini *impurity* (0 = a pure node = "
  "the best case). The bracket claim itself is defensible: scikit-learn's "
  "`feature_importances_` are normalised to sum to 1, so each lies in $[0,1]$, and "
  "the paper computed them in Google Colab (l. 41). So the defect is specifically "
  "the direction attached to 0, not the range. Severity minor: the paper's actual "
  "descriptor selection follows the correct direction, so no numerical result "
  "depends on the mis-stated sentence."),
 "missing_hypothesis": None,
 "stated_elsewhere": None,
 "counterexample": None,
 "checks": [],
 "passes": {
  "restate": "For each feature, Gini importance g \u2208 [0,1]; g = 0 is the "
             "lowest value and simultaneously the 'best possible' value; and a "
             "higher g indicates a greater impact on potency/bioactivity, the "
             "highest-g features being the crucial ones.",
  "attack": "No formalisable content (the paper never defines Gini importance), "
            "so the attack is on internal consistency. Instantiate with two "
            "features g1 = 0 and g2 = 0.4: the 'best possible' clause selects "
            "feature 1, the 'highest values are crucial' clause and the actual "
            "selection at l. 120 select feature 2. The claim set is "
            "unsatisfiable. The range claim [0,1] survives (sklearn normalises "
            "feature_importances_ to sum to 1).",
  "proof_steps": "No proof given. 'features with the highest Gini importance "
                 "... significantly impact potency' | OK. 'varies between 0 and "
                 "1' | OK under the normalised (sklearn) convention, GAP since "
                 "the normalisation is never stated. '0 representing the lowest "
                 "and best possible importance' | WRONG, contradicts the two "
                 "surrounding sentences and the paper's own use. 'A higher Gini "
                 "importance indicates greater.' | truncated sentence, flagged "
                 "only because it is the half of the contradiction.",
  "hypothesis_ledger": "Unstated and needed for the range claim: that the "
                       "importances are the normalised sklearn "
                       "feature_importances_ (raw mean-decrease-in-impurity "
                       "scores are not confined to [0,1]). No hypothesis "
                       "whatsoever can rescue '0 ... best possible' alongside "
                       "'highest ... crucial'.",
  "cross_statement": "l. 33 vs l. 120 ('developed utilizing the Gini importance "
                     "method ... with emphasis on key descriptors such as shadow "
                     "length along the Y-axis, AlogP98, ...'): the paper selects "
                     "high-importance descriptors, so its own practice refutes "
                     "the '0 is best' sentence. Independent of C01-C06."},
 "alternate_readings": [
  "Reading A ('0 representing the lowest, and [1] the best possible, "
  "importance' - a dropped clause): the sentence is then consistent, and the "
  "defect is editorial rather than mathematical. This reading is possible given "
  "how garbled the paragraph is (the next sentence is truncated mid-clause), and "
  "it is why the confidence is 0.74 rather than higher.",
  "Reading B (the authors transposed Gini impurity, for which 0 is indeed the "
  "best case): the sentence is then a genuine conceptual error about which "
  "quantity is being thresholded.",
  "Reading C (literal, as printed): a flat self-contradiction with the two "
  "adjacent sentences. Under B and C there is an error; under A there is not."],
 "prover_hint": "unclear",
 "prover_note": "Not formalisable - Gini importance is never defined in the "
                "paper; the defect is an internal contradiction in prose and "
                "should stay in the informal channel.",
 "new_claim_suggested": None
},
]

text = io.open(PAPER, encoding="utf-8").read()
for r in reviews:
    q = r["exact_quote"]
    if q is not None:
        assert q in text, (r["claim_id"], q[:60])
        print("quote OK", r["claim_id"])
io.open(OUT, "w", encoding="utf-8").write(
    json.dumps({"reviews": reviews}, indent=1, ensure_ascii=False))
print("wrote", OUT, len(reviews), "reviews")
