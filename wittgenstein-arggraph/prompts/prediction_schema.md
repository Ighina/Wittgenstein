The JSON object must have this shape:

```json
{
  "errors": [
    {
      "rank": 1,
      "error_category": "one of: {{spot_categories}}",
      "location": "where the error is: section + equation / figure and panel / table / theorem, as precisely as possible",
      "quote": "short verbatim span from the manuscript at the error site, or null",
      "description": "what exactly is wrong and why (concrete, checkable)",
      "node_ids": ["graph node ids involved; [] if no graph was provided"],
      "edge_ids": ["graph edge ids involved; [] if none"],
      "verification_route": "the verification route that exposed it, or null",
      "evidence": "the evidence from the manuscript that establishes the error",
      "confidence": 0.0,
      "minimal_repair": "the smallest correction or clarification that would fix it, or null"
    }
  ],
  "paper_verdict": "ERRORS_FOUND or NO_ERRORS_FOUND",
  "summary": "two or three sentences"
}
```

`confidence` is your probability (0–1) that this is a genuine significant error. `errors` may be empty.
