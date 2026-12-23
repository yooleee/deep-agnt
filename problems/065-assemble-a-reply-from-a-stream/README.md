# Assemble a Reply From a Stream

Level 1 · medium · LLM Fundamentals

[Original problem](https://deep-agnt.com/problems/65) · [Solution](solution.py)

Reconstruct a model reply from streamed events, including text, tool calls, token usage, stop reason and whether the stream completed.

`assemble` buffers fragments by block index and parses tool arguments when their block closes. It collects text and valid completed tool calls in index order, regardless of closure order. Invalid tool JSON and unfinished tool blocks are excluded. Provider error events raise `StreamError`.
