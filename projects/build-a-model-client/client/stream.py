def text_delta(event):
    
    if event['type'] == "content_block_delta":
        if event['delta']['type'] == 'text_delta':
            return event['delta']['text']

    return ""


def join_stream(events):
    running_text = ""

    for event in events:
        output = text_delta(event)

        if output != "":
            running_text += output

    return running_text


def stop_reason_of(events):

    for event in events:
        if event['type'] == "message_delta":
            return event['delta']['stop_reason']

    return None


def stream_reply(events):

    running_text = join_stream(events)
    stop_reason = stop_reason_of(events)

    
    return {
        'stop_reason': stop_reason,
        'content': [{'type': 'text', 'text': running_text}]
    }
