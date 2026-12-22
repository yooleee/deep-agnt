reasons = ["max_tokens", "tool_use", "refusal", "end_turn"]

def complete(llm, messages, max_tokens=200, max_continues=3):
    """Get the whole reply, continuing when it is cut off. Return text and status."""
    copy = list(messages)
    running_text = ""

    for _ in range(max_continues+1):

        response = llm.messages.create(messages=list(copy), max_tokens = max_tokens)
        running_text += response.text

        if response.stop_reason == "max_tokens":
            copy.append({"role": "assistant", "content": response.text})
            copy.append({"role": "user", "content": "please carry on."})


        if response.stop_reason == "tool_use":
            return {
                'text': running_text,
                'status': "tool_use"
                }

        if response.stop_reason == "refusal":
            return {
                'text': running_text,
                'status': "refused"
                }

        if response.stop_reason == "end_turn":
            return {
                'text': running_text,
                'status': "complete"
                }

        elif response.stop_reason not in reasons:
            raise ValueError


    return {"text": running_text, "status": "truncated"}
        
    
