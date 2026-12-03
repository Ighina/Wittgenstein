# orchestrate-math-v5: cost and outcome per run

Cost is the list-price figure Claude Code reports for the tokens used (a subscription is not billed per token). `fresh` = uncached input + cache writes + output, the tokens that are new work; cache reads are the context re-sent on every turn.

| run | profile (orch / audit / adv / prove / clean) | wall | cost | fresh tokens | output | cache reads | claims | Lean proved / refuted / failed | findings | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| orchestrate-math-v5-bal | balanced (opus-5-5 / opus / opus / sonnet / haiku) | 59.8 min | $10.84 | 1,285,700 | 223,828 | 8,755,292 | 47 | 6 / 1 / 0 | 5 | CRITICAL_ERRORS |
| orchestrate-math-v5-bal | balanced (opus-5-5 / opus / opus / sonnet / haiku) | 73.2 min | $11.29 | 1,283,944 | 215,979 | 12,887,817 | 33 | 16 / 0 / 2 | 3 | CRITICAL_ERRORS |
| orchestrate-math-v5-bal | balanced (opus-5-5 / opus / opus / sonnet / haiku) | 104.1 min | $34.29 | 3,097,268 | 743,281 | 39,908,514 | 98 | 18 / 2 / 3 | 13 | CRITICAL_ERRORS |
| orchestrate-math-v5-bal | balanced (opus-5-5 / opus / opus / sonnet / haiku) | 86.0 min | $19.68 | 2,196,740 | 425,748 | 18,431,884 | 52 | 11 / 4 / 1 | 22 | CRITICAL_ERRORS |
| orchestrate-math-v5-bal | balanced (opus-5-5 / opus / opus / sonnet / haiku) | 41.5 min | $6.09 | 663,607 | 105,675 | 4,747,944 | 24 | 3 / 2 / 0 | 11 | CRITICAL_ERRORS |
| orchestrate-math-v5-bal | balanced (opus-5-5 / opus / opus / sonnet / haiku) | 45.1 min | $5.74 | 663,710 | 124,340 | 4,905,047 | 14 | 3 / 1 / 1 | 6 | CRITICAL_ERRORS |
| orchestrate-math-v5-bal | balanced (opus-5-5 / opus / opus / sonnet / haiku) | 34.5 min | $20.72 | 1,170,492 | 302,825 | 14,973,314 | 23 | 3 / 2 / 0 | 11 | CRITICAL_ERRORS |
| orchestrate-math-v5-bal | balanced (opus-5-5 / opus / opus / sonnet / haiku) | 99.8 min | $11.90 | 1,571,475 | 243,827 | 13,138,424 | 28 | 11 / 2 / 3 | 2 | CRITICAL_ERRORS |

## Where the tokens went

### orchestrate-math-v5-bal

| role | agent calls | API calls | fresh tokens | output | cache reads | est. cost | share |
|---|---|---|---|---|---|---|---|
| orchestrator | 1 | 32 | 194,739 | 53,557 | 3,589,181 | $2.91 | 27% |
| statement-auditor | 2 | 9 | 121,138 | 17,799 | 318,493 | $0.91 | 8% |
| adversary | 6 | 55 | 652,264 | 131,211 | 3,214,993 | $5.91 | 54% |
| prover | 3 | 36 | 317,559 | 21,261 | 1,632,625 | $1.12 | 10% |

### orchestrate-math-v5-bal

| role | agent calls | API calls | fresh tokens | output | cache reads | est. cost | share |
|---|---|---|---|---|---|---|---|
| orchestrator | 1 | 52 | 211,038 | 58,378 | 6,589,763 | $3.93 | 35% |
| statement-auditor | 4 | 30 | 293,475 | 52,120 | 1,278,527 | $2.38 | 21% |
| adversary | 5 | 49 | 418,003 | 73,060 | 2,427,509 | $3.58 | 32% |
| prover | 3 | 53 | 361,428 | 32,421 | 2,592,018 | $1.41 | 12% |

### orchestrate-math-v5-bal

| role | agent calls | API calls | fresh tokens | output | cache reads | est. cost | share |
|---|---|---|---|---|---|---|---|
| orchestrator | 1 | 83 | 495,462 | 152,349 | 21,958,555 | $11.28 | 33% |
| statement-auditor | 4 | 36 | 369,043 | 75,297 | 1,973,865 | $3.13 | 9% |
| adversary | 13 | 188 | 1,856,964 | 482,229 | 14,310,658 | $18.52 | 54% |
| prover | 4 | 40 | 375,799 | 33,406 | 1,665,436 | $1.36 | 4% |

### orchestrate-math-v5-bal

| role | agent calls | API calls | fresh tokens | output | cache reads | est. cost | share |
|---|---|---|---|---|---|---|---|
| orchestrator | 1 | 64 | 328,576 | 102,111 | 10,898,793 | $6.49 | 33% |
| statement-auditor | 4 | 27 | 270,213 | 52,196 | 1,186,767 | $2.25 | 11% |
| adversary | 7 | 84 | 933,273 | 230,094 | 5,476,150 | $8.88 | 45% |
| prover | 3 | 28 | 664,678 | 41,347 | 870,174 | $2.06 | 10% |

### orchestrate-math-v5-bal

| role | agent calls | API calls | fresh tokens | output | cache reads | est. cost | share |
|---|---|---|---|---|---|---|---|
| orchestrator | 5 | 44 | 212,191 | 37,262 | 3,167,311 | $2.74 | 45% |
| statement-auditor | 1 | 5 | 66,047 | 10,916 | 128,736 | $0.51 | 8% |
| adversary | 3 | 25 | 289,091 | 53,967 | 1,280,997 | $2.56 | 42% |
| prover | 1 | 6 | 96,278 | 3,530 | 170,900 | $0.28 | 5% |

### orchestrate-math-v5-bal

| role | agent calls | API calls | fresh tokens | output | cache reads | est. cost | share |
|---|---|---|---|---|---|---|---|
| orchestrator | 1 | 25 | 143,272 | 40,954 | 2,179,272 | $2.00 | 35% |
| statement-auditor | 1 | 9 | 89,546 | 14,660 | 408,073 | $0.75 | 13% |
| adversary | 2 | 25 | 225,565 | 50,319 | 1,473,388 | $2.25 | 39% |
| prover | 2 | 22 | 205,327 | 18,407 | 844,314 | $0.74 | 13% |

### orchestrate-math-v5-bal

| role | agent calls | API calls | fresh tokens | output | cache reads | est. cost | share |
|---|---|---|---|---|---|---|---|
| orchestrator | 1 | 54 | 304,831 | 78,458 | 6,673,466 | $7.12 | 34% |
| statement-auditor | 1 | 10 | 112,036 | 30,895 | 574,872 | $1.62 | 8% |
| adversary | 4 | 93 | 636,810 | 187,043 | 7,401,500 | $11.60 | 56% |
| prover | 2 | 10 | 116,815 | 6,429 | 323,476 | $0.37 | 2% |

### orchestrate-math-v5-bal

| role | agent calls | API calls | fresh tokens | output | cache reads | est. cost | share |
|---|---|---|---|---|---|---|---|
| orchestrator | 1 | 55 | 235,767 | 75,542 | 7,438,419 | $4.51 | 38% |
| statement-auditor | 3 | 21 | 225,819 | 43,266 | 880,584 | $1.82 | 15% |
| adversary | 4 | 36 | 344,944 | 54,411 | 1,964,924 | $2.84 | 24% |
| prover | 3 | 59 | 764,945 | 70,608 | 2,854,497 | $2.73 | 23% |

