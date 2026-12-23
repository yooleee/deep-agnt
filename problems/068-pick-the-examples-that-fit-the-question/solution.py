def pick_examples(question, pool, k=2):
    """The k examples that best fit the question, best first."""
    evals = {}

    criteria = [
        "Completely unrelated",
        "Somewhat unrelated",
        "Similar topic",
        "Somewhat relevant customer issue",
        "Highly relevant customer issue"
    ]

    for i, example in enumerate(pool):
        evals[f'example_{i}'] = {
            'type': 'score',
            'instructions': f"""
            Compare the customer issue with this ticket: {example['ticket']}
            Evaluate how similar their customer issues are rather than the
            shared vocabulary """,
            'criteria': criteria
            }

    answers = jev.ask(question, evals)

    similarities = []

    for i in range(len(pool)):
        scores = answers[f"example_{i}"]['score']
        similarities.append((i, scores))

    ranked = sorted(similarities, key=lambda i: i[1], reverse=True)
    top_k = ranked[:k]

    results = []

    for index, _ in top_k:
        results.append(pool[index])

    return results
    


def few_shot_messages(question, examples):
    """The examples as earlier turns, best one nearest the question, then the question."""
    
    messages = []

    for example in reversed(examples):
        messages.append({'role': 'user', 'content': example['ticket']})
        messages.append({'role': 'assistant', 'content': example['label']})

    messages.append({'role': 'user', 'content': question})
    
    return messages



