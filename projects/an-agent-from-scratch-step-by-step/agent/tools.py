def param_schema(kind, description):
    return {
        'type': kind,
        'description': description
    }


def required_params(params):
    required_list = []
    
    for key in params:
        if True in params.get(key):
            required_list.append(key)

    return required_list


def tool_spec(name, description, params):
    required = required_params(params)
    properties = {}


    if params:
        for key in params:
            param_list = list(params.get(key))
            properties[key] = param_schema(param_list[0], param_list[1])

    return {
        'name': name,
        'description': description,
        'input_schema': {
            'type': 'object',
            'properties': properties,
            'required': required,
            },
    }


def tool_result(tool_use_id, content, is_error=False):

    result = {
        "type": "tool_result",
        "tool_use_id": tool_use_id,
        "content": str(content),
    }

    if is_error:
        result['is_error'] = is_error

    return result


def run_tool(block, registry):
    if block['name'] not in registry:
        return tool_result(block['id'],content=f"unknown tool {block['name']!r}", is_error=True)

    try:
        tool = registry[block['name']]
        return tool_result(block['id'], tool(**block['input']))

    except Exception as e:
        return tool_result(block['id'], f"{type(e).__name__}: {e}", is_error=True)
