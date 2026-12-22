def text_of(reply):
    text = ""
    
    if reply is None:
        return None

    if "content" not in reply.keys():
        return text
    
    for content in reply["content"]:
        if content["type"] == "text":
            text += content["text"]

    return text
        


"""

{"stop_reason": "end_turn", "content": 
[{"type": "text", "text": "Hello, "}, 
{"type": "tool_use", "id": "a", "name": "x", "input": {}}, 
{"type": "text", "text": "world."}]
}

"""


def is_cut_off(reply):
    
    
    if "stop_reason" in reply.keys() and reply["stop_reason"] == "max_tokens":
        return True

    return False


def usage_of(reply):
    in_tokens = 0
    out_tokens = 0
    
    if "usage" in reply.keys():

        if "input_tokens" in reply["usage"].keys():
            in_tokens = reply["usage"]["input_tokens"]

        if "output_tokens" in reply["usage"].keys():
            out_tokens = reply["usage"]["output_tokens"]

    return (in_tokens, out_tokens)


def ask(model, messages, system=None, max_tokens=300):

    response = model.chat(messages, system=system, max_tokens=max_tokens)
    return response


CONTINUE = "Continue exactly where you stopped. Repeat nothing."

def ask_whole(call, messages, max_continues=2):
    copy = list(messages)
    running_text = ""
    
    for continues in range(max_continues+1):
        reply = call(list(copy))
        running_text += text_of(reply)

        if is_cut_off(reply):
            copy.append(assistant_message(text_of(reply)))
            copy.append(user_message(CONTINUE))

        else:
            return (running_text, True)

    return (running_text, False)
