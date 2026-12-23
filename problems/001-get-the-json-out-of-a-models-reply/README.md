# Get the JSON Out of a Model's Reply

Level 1 · easy · LLM Fundamentals

[Original problem](https://deep-agnt.com/problems/1) · [Solution](solution.py)

Extract a JSON object from a model reply that may include prose or a Markdown fence. Return a dictionary when parsing succeeds, otherwise `None`.

`parse_model_json` parses the text between the first opening brace and last closing brace. It accepts only an object. Unlike Problem 2, this task deliberately extracts JSON from surrounding text.
