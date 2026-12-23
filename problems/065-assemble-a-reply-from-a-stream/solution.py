import json


def assemble(events):
    """Rebuild the reply from its stream events."""

    r = {
        "text": "", "tool_calls": [],
        "input_tokens": 0, "output_tokens": 0,
        "stop_reason": None, "complete": False
    }

    blocks = {}
    
    for event in events:
        kind = event["type"]

        if kind == "message_start":
            r["input_tokens"] = event["message"]["usage"]["input_tokens"]

        elif kind == "content_block_start":
            
            block = event["content_block"]
            blocks[event["index"]] = {"type": block["type"], "buffer": "", **block}

        elif kind == "content_block_delta":
            delta = event["delta"]
            block = blocks[event["index"]]

            if delta["type"] == "text_delta":
                block["buffer"] += delta["text"]

            elif delta["type"] == "input_json_delta":
                block["buffer"] += delta["partial_json"]

        elif kind == "content_block_stop":
            block = blocks[event["index"]]
            block["done"] = True

            if block["type"] == "tool_use":
                try:
                    parse = json.loads(block["buffer"]) if block["buffer"] else {}
                except json.JSONDecodeError:
                    continue

                else: 
                    block["tool_call"] = {
                        "id": block["id"],
                        "name": block["name"],
                        "input": parse
                        }

        elif kind == "message_delta":
            r["stop_reason"] = event["delta"]["stop_reason"]
            r["output_tokens"] = event["usage"]["output_tokens"]

        elif kind == "message_stop":
            r["complete"] = True

        elif kind == "error":
            raise StreamError(event['error']['message'])

    for index in sorted(blocks):
        block = blocks[index]
        if block["type"] == "text":
                r["text"] += block["buffer"]

        elif "tool_call" in block:
            r['tool_calls'].append(block['tool_call'])


    return r

