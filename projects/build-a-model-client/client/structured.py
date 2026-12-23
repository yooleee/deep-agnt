def strip_fence(text):
    text = text.strip()
    
    if not text.startswith("```"):
        return text

    for char in text:
        if char == '{':
            start = text.index(char)
        if char == '}':
            stop = text.index(char)

    lines = text.splitlines()
    lines = lines[1:]

    if lines and lines[-1].strip() == "```":
        lines = lines[:-1]

    return "\n".join(lines).strip()


import json

def parse_json(text):

    if "{" not in text or "}" not in text:
        return None

    text = strip_fence(text)
    start = text.find("{")
    end = text.rfind("}")

    try:
        return json.loads(text[start:end+1])

    except json.JSONDecodeError:
        return None


def find_problem(obj, schema):
    if obj is None:
        return "the reply was not a JSON object"

    for key in schema:
        if key not in obj:
            return f"the field '{key}' is missing"

        if type(obj[key]) != schema[key]:
            return f"the field '{key}' should be of type {schema[key].__name__}"


def correction(problem):
    return {'role': 'user', 'content': f"That reply could not be used: {problem}. Send only the corrected JSON object."}


def ask_json(call, prompt, schema, max_attempts=3):
    messages = [user_message(prompt)]

    for attempts in range(max_attempts):
        text = text_of(call(messages))
        obj = parse_json(text)
        problem = find_problem(obj, schema)
        
        if problem is None:
            return obj

        
        messages.extend([assistant_message(text), correction(problem)])
        

    return None
