# Validate LLM Structured Output

Level 1 · easy · LLM Fundamentals

[Original problem](https://deep-agnt.com/problems/2) · [Solution](solution.py)

Validate a complete JSON reply against a mapping of required field names to Python types. Reject invalid JSON, non-object values, missing fields and incorrect types, and discard extra fields.

`parse_model_json` parses the whole reply. `validate_response` builds a new dictionary containing only the requested fields. Booleans are rejected when an integer is required, but accepted when the schema explicitly requests `bool`.
