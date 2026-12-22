def count_tokens(text):
    """Number of tokens, excluding any special tokens."""
    tokens = tokenizer.tokenize(text)
    return len(tokens)


def roundtrip(text):
    """Encode then decode, returning the original text."""

    ids = tokenizer.encode(text, add_special_tokens = False)
    returned_text = tokenizer.decode(ids, add_special_tokens = True)
    
    return returned_text


def token_strings(text):
    """The individual tokens, in order, as strings."""
    
    ids = tokenizer.encode(text, add_special_tokens=False)
    strings = tokenizer.convert_ids_to_tokens(ids)
    return strings
