def text_blocks(response):
    content = []

    if 'content' not in response:
        return content

    for block in response['content']:
        if block['type'] == 'text':
            content.append(block['text'])

    return content


def text_of(response):
    content = text_blocks(response)
    joined = ''

    if not content:
        return ''

    
    for text in content:
        joined += text + "\n"

    return joined.strip()


def tool_uses(response):
    content = []

    if 'content' not in response:
        return content

    for block in response['content']:
        if block['type'] == 'tool_use':
            content.append(block)

    return content


def wants_tool(response):
    if not response or ('stop_reason' not in response):
        return False

    return True if response['stop_reason'] == 'tool_use' else False


def assistant_message(response):
    return {
        'role': 'assistant',
        'content': response['content'] if 'content' in response else []
    }
