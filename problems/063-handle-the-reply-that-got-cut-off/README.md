# Handle the Reply That Got Cut Off

Level 1 · medium · LLM Fundamentals

[Original problem](https://deep-agnt.com/problems/63) · [Solution](solution.py)

Continue a reply cut off by the output-token limit while preserving why the response ultimately stopped.

`complete` adds partial answers and continuation requests to a copied message list, then joins the returned text. It distinguishes completion, tool use, refusal and exhausted continuations. Three permitted continuations allow four calls, and exhausted continuations return the accumulated text with a truncated status.
