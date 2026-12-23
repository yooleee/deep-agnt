def format_chat(messages):
    """The prompt string, ready for the assistant to continue."""
    
    if tokenizer.chat_template:
        messages = tokenizer.apply_chat_template(
            messages,
            tokenize = False,
            add_generation_prompt=True)

        return messages

    else:
        return "\n".join(f"{message['role']}: {message['content']}" for message in messages)


def format_for_training(messages):
    """The full conversation including the assistant's reply."""
    
    if tokenizer.chat_template:
        messages = tokenizer.apply_chat_template(
            messages,
            tokenize = False,
            add_generation_prompt=False)

        return messages

    else:
        return "\n".join(f"{message['role']}: {message['content']}" for message in messages)
