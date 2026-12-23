def pick_examples(question, pool, k=2):
    """The k examples that best fit the question, best first."""
    tickets = []

    for example in pool:
        tickets.append(example['ticket'])

    embeddings = embedder.embed([question] + tickets)
    
    question_embedding = embeddings[0]
    ticket_embeddings = embeddings[1:]
    similarities = []

    for index, embedding in enumerate(ticket_embeddings):
        similarity = cosine(question_embedding, embedding)
        similarities.append((index, similarity))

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



