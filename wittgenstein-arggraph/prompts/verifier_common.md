## How to judge

You receive a batch of graph **items** — nodes (propositions) and edges (relations between propositions) — that were all routed to the verification route above, plus the manuscript evidence linked to them. Judge every item, independently and on the evidence. Most items in a published paper are fine; an item is only failing when you can say concretely what is wrong.

For a **node**, assess the proposition itself under this route.
For an **edge**, assess the **link**: does the source really give the target what the relation claims?

- `CONTRADICTS` edges record an apparent conflict. Try to reconcile it (different conditions, units, subsets, rounding, notation). Reconciled → status `VERIFIED`. Genuine and unresolved → status `CONTRADICTED`.
- `UNDERCUTS` edges: if the undercut really defeats the inference into the target → status `FAILED`; if the inference survives → `VERIFIED`.

Typed output — never a bare true/false:

- `status`: one of {{statuses}}.
  - `VERIFIED` — checked and it holds. `CONDITIONAL` — holds only under conditions you list in `conditions`. `INCONSISTENT` — disagrees with other content of the manuscript. `FAILED` — wrong, or does not follow. `CONTRADICTED` — in unresolved conflict with another proposition. `UNDETERMINED` — you could not settle it from the evidence given (this is not a pass). `HUMAN_REVIEW_REQUIRED` — needs information no automated reader has; say what in `needed_information`. `ASSUMED` — an assumption taken as given with nothing to check. Do not use `UNVERIFIED`.
- `verdict`: one of {{verdicts}}.
- `conditions`: assumptions, definitions or premises the verdict depends on ([] if none).
- `error_likelihood`: 0–1, your probability that this item is a genuine significant error in the manuscript. Calibrate: 0.05 for an item you checked and found sound, 0.5 for a real unresolved doubt, above 0.8 only when you can exhibit the error.
- `candidate_error`: true when the item should be considered a significant error of the manuscript.
- `error_category`: when `candidate_error` is true, one of {{spot_categories}}; otherwise null.
- `rationale`: what you checked and what you found — specific values, steps, panels, quotes. For a failing item, state exactly what is wrong and where.
- `formalisation_attempted`, `lean_candidate`: see the route instructions; default false and null.
- `needed_information`: what is missing, for `UNDETERMINED` / `HUMAN_REVIEW_REQUIRED`; otherwise null.

Absence of verification is never proof of correctness: if you did not actually check an item, its status is `UNDETERMINED`, not `VERIFIED`.

## Items to verify

{{item_listing}}

## Evidence from the manuscript

Excerpts are verbatim. `[[FIGURE Fxxx | file: figures/Fxxx.ext]]` marks an image; the listed image files are in the current directory — view them with the Read tool whenever an item concerns what a figure shows.

{{evidence}}

{{output_instructions}}

Every item ID listed above must appear exactly once. Shape:

`{"verdicts": [{"id": "N001", "status": "...", "verdict": "...", "conditions": [], "error_likelihood": 0.0, "candidate_error": false, "error_category": null, "rationale": "...", "formalisation_attempted": false, "lean_candidate": null, "needed_information": null}]}`
