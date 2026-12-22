import json


def parse_stream(chunks):
    """Return (parsed_json, chunks_consumed), or (None, len(chunks)) if incomplete."""

    collected = ""
    chunks_consumed = 0
    depth = 0

    in_string = False
    escaped = False

    for chunk in chunks:
        chunks_consumed += 1

        for char in chunk:
            if char != '{' and not collected:
                continue

            collected += char

            if in_string:
                if escaped:
                    escaped = False

                elif char == '\\':
                    escaped = True

                elif char == '"':
                    in_string = False

                continue

            if char == '"':
                in_string = True

            elif char == "{":
                depth += 1

            elif char == "}":
                depth -= 1

                if depth == 0:
                    return json.loads(collected), chunks_consumed

    return (None, len(chunks))

            
