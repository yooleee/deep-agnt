def user_message(text):
    return {'role': 'user', 'content': text}


def assistant_message(text):
    return {'role': 'assistant', 'content': text}


def add_turn(history, question, answer):

    updated_history = history.copy()
    updated_history.extend([user_message(question), assistant_message(answer)])

    return updated_history
