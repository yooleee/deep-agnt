def build_prompt(question, docs, k=3):
    """The instruction, the k most relevant documents (most relevant last), then the question."""

    evals = {}

    criteria = [
        "Completely unrelated",
        "Somewhat unrelated",
        "Similar base policy",
        "Somewhat relevant policy",
        "Highly relevant policy"
    ]

    for i, policy in enumerate(docs):
        evals[f'doc_{i}'] = {
            'type': 'score',
            'instructions': f"""
            Compare the staff member's question with this policy: {policy['text']}
            Evaluate whether the policy answers the question by meaning rather than the
            shared vocabulary""",
            'criteria': criteria
            }

    answers = jev.ask(question, evals)

    relevancies = []

    for i in range(len(docs)):
        scores = answers[f"doc_{i}"]['score']
        relevancies.append((i, scores))

    ranked = sorted(relevancies, key=lambda i: i[1])
    top_k = ranked[-k:]

    results = []

    for i, _ in top_k:
        results.append(docs[i])

    parts = [INSTRUCTION]
    parts += [f'<doc id="{doc["id"]}">{doc["text"]}</doc>' for doc in results]
    parts.append("Question: " + question)
    return "\n\n".join(parts)
