def build_prompt(question, docs, k=3):
    """The instruction, the k most relevant documents (most relevant last), then the question."""

    texts = []
    similarities = []

    for doc in docs:
        texts.append(doc['text'])

    embeddings = embedder.embed([question] + texts)
    
    question_embeddings = embeddings[0]
    doc_embeddings = embeddings[1:]

    for i, embedding in enumerate(doc_embeddings):
        similarity = cosine(question_embeddings, embedding)
        similarities.append((i, similarity))

    ranked = sorted(similarities, key=lambda i: i[1])
    top_k = ranked[-k:]

    results = []
    for i, _ in top_k:
        results.append(docs[i])

    parts = [INSTRUCTION]
    parts += [f'<doc id="{doc["id"]}">{doc["text"]}</doc>' for doc in results]
    parts.append("Question: " + question)
    return "\n\n".join(parts)
