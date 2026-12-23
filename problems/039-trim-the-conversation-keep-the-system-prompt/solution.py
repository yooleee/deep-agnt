from agentkit.tokenizer import count_tokens


def trim_history(messages, max_tokens):
    """Drop old turns until the conversation fits. Never the system prompt."""
    if count_tokens(messages) <= max_tokens:
        return messages

    system = messages[0]
    middle = messages[1:-1]
    last_user = messages[-1]


    while middle and count_tokens([system] + middle + [last_user]) > max_tokens:
        middle = middle[2:]

    words = last_user['content'].split()

    while words and count_tokens([system] + middle + [last_user]) > max_tokens:
        words = words[1:]
        last_user = {**last_user, "content": " ".join(words)}

    return [system] + middle + [last_user]

        

        

        

