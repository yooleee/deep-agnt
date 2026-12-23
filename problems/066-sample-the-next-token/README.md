# Sample the Next Token

Level 1 · medium · LLM Fundamentals

[Original problem](https://deep-agnt.com/problems/66) · [Solution](solution.py)

Convert logits to token probabilities using temperature and top-p filtering, then sample an index from a supplied uniform draw.

`next_token_probs` uses numerically stable softmax, keeps the smallest ranked prefix meeting top-p, and renormalizes. Temperature zero selects the first maximum. `sample` walks cumulative probabilities in token order and falls back to the last positive-probability token if floating-point rounding leaves the total short of one.
