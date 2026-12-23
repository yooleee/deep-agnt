# Ask Again When the JSON Is Wrong

Level 1 · medium · LLM Fundamentals

[Original problem](https://deep-agnt.com/problems/62) · [Solution](solution.py)

Obtain JSON that passes a supplied validator, using a bounded sequence of correction attempts.

`ask_for_json` retains the original prompt and adds each unsuccessful reply plus the validator’s feedback before asking again. It returns the accepted object or `None` when attempts are exhausted. Unlike transport retries, each retry changes the conversation to address the content failure.
