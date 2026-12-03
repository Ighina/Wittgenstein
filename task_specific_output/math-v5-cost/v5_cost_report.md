# orchestrate-math-v5: cost and outcome per run

Cost is the list-price figure Claude Code reports for the tokens used (a subscription is not billed per token). `fresh` = uncached input + cache writes + output, the tokens that are new work; cache reads are the context re-sent on every turn.

| run | profile (orch / audit / adv / prove / clean) | wall | cost | fresh tokens | output | cache reads | claims | Lean proved / refuted / failed | findings | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| orchestrate-math-v5-bal | balanced (opus-5-5 / opus / opus / sonnet / haiku) | 27.6 min | $8.34 | 916,877 | 170,422 | 7,062,784 | 41 | 0 / 1 / 0 | 7 | CRITICAL_ERRORS |
| orchestrate-math-v5-eco | economy (sonnet-5-5 / sonnet / sonnet / sonnet / haiku) | 156.2 min | $6.08 | 1,436,955 | 222,898 | 14,001,701 | 21 | 8 / 4 / 0 | 10 | CRITICAL_ERRORS |

## Where the tokens went

### orchestrate-math-v5-bal

| role | agent calls | API calls | fresh tokens | output | cache reads | est. cost | share |
|---|---|---|---|---|---|---|---|
| orchestrator | 1 | 28 | 170,082 | 44,135 | 2,779,757 | $2.36 | 28% |
| statement-auditor | 1 | 5 | 54,035 | 3,809 | 172,535 | $0.36 | 4% |
| adversary | 6 | 63 | 592,282 | 113,822 | 3,497,469 | $5.46 | 65% |
| prover | 1 | 4 | 46,340 | 2,765 | 118,261 | $0.15 | 2% |
| cleanup | 1 | 13 | 54,138 | 5,891 | 494,762 | $0.01 | 0% |

### orchestrate-math-v5-eco

| role | agent calls | API calls | fresh tokens | output | cache reads | est. cost | share |
|---|---|---|---|---|---|---|---|
| orchestrator | 3 | 72 | 314,370 | 67,465 | 6,386,848 | $2.01 | 33% |
| statement-auditor | 2 | 11 | 182,383 | 25,763 | 464,776 | $0.64 | 11% |
| adversary | 3 | 37 | 253,213 | 37,517 | 2,158,053 | $1.10 | 18% |
| prover | 6 | 71 | 567,770 | 68,605 | 3,010,682 | $2.28 | 37% |
| cleanup | 1 | 29 | 119,219 | 23,548 | 1,981,342 | $0.04 | 1% |

