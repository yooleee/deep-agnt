import math


def next_token_probs(logits, temperature=1.0, top_p=1.0):
    """Turn logits into probabilities, applying temperature and top-p."""

    if temperature == 0:
        probabilities = [0.0] * len(logits)
        probabilities[logits.index(max(logits))] = 1.0
        return probabilities

    divided = [logit / temperature for logit in logits]
    top = max(divided)
    raised = [math.exp(logit - top) for logit in divided]
    total = sum(raised)
    normalized = [value / total for value in raised]

    if top_p == 1.0:
        return normalized

    probabilities = [0.0] * len(logits)
    prob_sum = 0

    for i in sorted(range(len(normalized)), key=lambda i: (-normalized[i], i)):

        prob_sum += normalized[i]
        probabilities[i] = normalized[i]

        if prob_sum >= top_p:
            break

    probabilities = [prob / prob_sum for prob in probabilities]
    return probabilities


def sample(probs, u):
    """The index chosen by a uniform number u in [0, 1)."""
    running_total = 0
    latest = 0

    for i, prob in enumerate(probs):

        if prob > 0:
            latest = i

        running_total += prob
        if u < running_total:
            return i
            
    return latest
