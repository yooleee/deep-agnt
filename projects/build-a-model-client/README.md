# Build a model client

[Original project](https://deep-agnt.com/projects/model-client) · 27 of 27 steps passed on Deep-Agnt

Build a small client around a model API that manages conversation history, retries, response continuation, JSON correction, streaming and usage costs.

[client/client.py](client/client.py) connects the helpers through a retried, metered call. Normal messages use conversation history and save the combined response as one turn. JSON requests use a separate temporary conversation containing the prompt, invalid replies and correction messages. Both paths forward the updated messages on each attempt.

The supporting modules handle [messages](client/messages.py), [replies and continuation](client/reply.py), [JSON parsing and validation](client/structured.py), [text streams](client/stream.py), [retries](client/retry.py) and [cost accounting](client/cost.py). The ledger sums rounded per-call charges. Streaming reconstructs text and stop reason, while Problem 65 also handles tool calls and usage.

This client focuses on obtaining usable replies. The general agent adds tool execution. The lesson supplies the model and puts earlier helper functions in scope.
