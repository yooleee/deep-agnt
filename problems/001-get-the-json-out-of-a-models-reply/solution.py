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
