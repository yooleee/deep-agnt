
def ask_for_json(llm, prompt, schema, max_attempts=3):
    """Ask until the reply validates. Return the object, or None after max_attempts."""
    messages = [{"role": "user", "content": prompt}]
    
    for attempt in range(max_attempts):
        response = llm.messages.create(messages=list(messages), max_tokens = 300)
        obj, error = validate(response.text, schema)

        if error is None:
            return obj
        
        messages.append({"role": "assistant", "content": response.text})
        messages.append({
            "role": "user",
             "content": f"Json response invalid due to {error}, please try again."
             })
        
    return None
    
