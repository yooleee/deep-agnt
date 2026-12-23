# Format a Conversation With a Chat Template

Level 1 · medium · LLM Fundamentals

[Original problem](https://deep-agnt.com/problems/14) · [Solution](solution.py)

Format a conversation for either generation or training using the tokenizer’s chat template.

`format_chat` adds an assistant-generation opening, while `format_for_training` renders the completed conversation without that opening. Both return strings. If no template is available, they join messages as newline-separated `role: content` lines.
