# Make Your First Model Call

Level 1 · easy · LLM Fundamentals

[Original problem](https://deep-agnt.com/problems/60) · [Solution](solution.py)

Make one model request with system instructions, a user question and an output-token limit. Return the reply text, stop reason and input/output token counts.

`first_call` uses the supplied `llm.messages.create` interface and strips surrounding whitespace from the returned text. Keeping the stop reason distinguishes a complete response from one cut off by the output limit, even when both contain readable text.
