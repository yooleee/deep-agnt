def tool_spec(name, description, properties=None, required=None):
    return {
        'name': name,
        'description': description,
        'input_schema': {
            'type': 'object',
            'properties': properties.copy() if properties is not None else {},
            'required': required.copy() if required is not None else []
        }
    }


def tool_specs():
    tools = []

    tools.append(
        tool_spec(
            name = "list_files",
            description = "Lists all available files."
        )
    )

    tools.append(
        tool_spec(
            name = "read_file",
            description = "Reads and returns the contents of the file at the specified path",
            properties = {"path": {"type": "string"}},
            required = ["path"]
        )
    )

    tools.append(
        tool_spec(
            name = "write_file",
            description = (
                "Creates or overwrites a file with new content."
                "Always read a file before overwriting it."
                "Provide the complete file content, not just the changed sections."
                "Never create or modify files in tests/"
            ),
            properties = {"path": {"type": "string"}, "content": {"type": "string"}},
            required = ["path", "content"]
        )
    )

    tools.append(
        tool_spec(
            name = "grep",
            description = "Searches files for a given pattern",
            properties = {"pattern": {"type": "string"}},
            required = ["pattern"]
        )
    )

    tools.append(
        tool_spec(
            name = "run_tests",
            description = "Runs all available tests."
        )
    )

    return tools


def format_tests(result):
    if result['passed'] == True:
        return result['summary']

    output = result['summary']

    for lines in result['failures']:
        output += "\n  " + lines

    return output


def run_tool(workspace, name, arguments):
    if name == "list_files":
        return "\n".join(workspace.list())

    if name == "read_file":
        return workspace.read(arguments["path"])

    if name == "write_file":
        return workspace.write(arguments["path"], arguments["content"])

    if name == "grep":
        matches = (workspace.grep(arguments["pattern"]))

        return "\n".join(matches) if matches else "(no matches)"

    if name == "run_tests":
        return format_tests(workspace.run_tests())


    else:
        raise ValueError(f"unknown tool '{name}'; the tools are list_files, read_file, write_file, grep, run_tests")


def guard_write(path):
    if path.startswith('tests/') or "/tests/" in path or path == 'tests':
        return f"refused: {path} is under tests/, and the tests are not yours to change"

    return None


def call_tool(workspace, block):
    try:

        if block['name'] == "write_file":
            check = guard_write(block['input']['path'])

            if isinstance(check, str):
                return (check, True)
    
        return (run_tool(workspace, block['name'], block['input']), False)

    except Exception as e:
        return ((f"{type(e).__name__}: {e}"), True)


def tool_result(block, content, is_error=False):
    
    result = {
        'type': 'tool_result',
        'tool_use_id': block['id'],
        'content': str(content)
    }

    if is_error:
        result['is_error'] = is_error

    return result


def system_prompt():
    prompt = """
    You are a careful coding agent that has access to a series
    of tools for completing calls. 
    Read the file or content before making any changes.
    When sending a file, send the complete content and not only 
    the modified sections. 
    When prompted to, run every test.
    Do not modify any file under tests/.
    """

    return prompt


def open_conversation(task):
    return [{
        'role': 'user',
        'content': task
    }]


def text_of(reply):
    response = []
    joined = ""
    
    if 'content' not in reply:
        return joined

    for block in reply['content']:
        if block['type'] == 'text':
            response.append(block['text'])


    for text in response:
        joined += text + '\n'

    return joined.strip()


def turn_results(workspace, reply):
    output = []

    for block in reply['content']:
        if block['type'] == 'tool_use':
            content, check = call_tool(workspace, block)
            result = tool_result(block, content, is_error=check)
            output.append(result)

    return {
        'role': 'user',
        'content': output
    }


def run_coding_agent(task, model, workspace, max_turns=12):
    model.system = system_prompt()
    messages = open_conversation(task)

    for turns in range(max_turns):
        reply = model.chat(messages, tools=tool_specs())

        if reply['stop_reason'] != "tool_use":
                text = text_of(reply)

                if text:
                    return text
            
                return f"The model stopped without an answer (stop_reason={reply['stop_reason']})."

        messages.append({"role": "assistant", "content": reply['content']})
        messages.append(turn_results(workspace, reply))

    return f"Stopped after {max_turns} turns without an answer."
