import json

def parse_model_json(reply):
    """Return the JSON object in a model's reply, or None if there isn't one."""

    if reply is None:
        return None

    json_start = reply.find("{")
    json_end = reply.rfind("}")

    json_output = reply[json_start:json_end+1]
            
    try:
        if isinstance(json.loads(json_output), dict):
            return json.loads(json_output)
        
    except json.JSONDecodeError:
        return None

def validate_response(raw, schema):
    """Parse and validate a model's JSON reply against a {field: type} schema.

    Return the cleaned dict, or None if it cannot be trusted.
    """

    output = {}
    parsed_raw = parse_model_json(raw)

    if parsed_raw is None or schema is None:
        return None

    for key in schema:
        if key in parsed_raw and not(schema[key] is int and isinstance(parsed_raw[key], bool)):
            if isinstance(parsed_raw[key], schema[key]):
                output[key] = parsed_raw[key]
        else:
            return None

    return output if output.keys() == schema.keys() else None

    
    
