# Price a Call

Level 1 · easy · LLM Fundamentals

[Original problem](https://deep-agnt.com/problems/64) · [Solution](solution.py)

Calculate model-call costs from input, output and cache token counts using integer rates in micro-dollars per million tokens.

`raw_cost` retains unrounded products. `call_cost` rounds one call upward, while `cost_report` aggregates products before rounding per-model and overall totals. This differs from the model-client ledger, which sums individually rounded call costs. Missing counters count as zero, and unknown model prices are reported separately.
