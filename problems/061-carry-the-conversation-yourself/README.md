# Carry the Conversation Yourself

Level 1 · easy · LLM Fundamentals

[Original problem](https://deep-agnt.com/problems/61) · [Solution](solution.py)

Maintain a conversation across model calls. A failed request must leave the previous history unchanged and propagate its error.

`Chat.send` appends the question, sends a snapshot of the message list, and records the assistant response on success. If the call fails, it removes the pending question. The model-client project uses a related approach, replacing history only after a successful exchange.
