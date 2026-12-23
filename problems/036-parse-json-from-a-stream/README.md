# Parse JSON From a Stream

Level 1 · medium · LLM Fundamentals

[Original problem](https://deep-agnt.com/problems/36) · [Solution](solution.py)

Read streamed text fragments until a JSON object closes. Return the parsed object and number of fragments consumed, or `None` with the count if the object remains incomplete.

`parse_stream` tracks brace depth, quoted strings and escape characters so braces inside strings do not end the object. It stops consuming fragments once the object closes and parses the collected text. Closed but invalid JSON raises a parsing error.
