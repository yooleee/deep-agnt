# Round-Trip Text Through a Tokenizer

Level 1 · easy · LLM Fundamentals

[Original problem](https://deep-agnt.com/problems/12) · [Solution](solution.py)

Use a supplied tokenizer to count tokens, round-trip text through encoding and decoding, and inspect vocabulary token strings.

`roundtrip` encodes without adding special tokens. Token strings reveal how the tokenizer splits text, including spaces attached to tokens. They differ from decoded text, which reconstructs readable output. Problem 14 adds conversation formatting on top of tokenization.
