import time
from agentkit import APIError, RateLimitError, OverloadedError


def ask_with_backoff(llm, prompt, max_retries=5, base_delay=1.0, max_delay=30.0, jitter=None, sleep=time.sleep):
    """Retry busy signals with capped, jittered exponential backoff. Re-raise anything else."""
    delay = base_delay

    for retry in range(max_retries + 1):

        try:
            return llm.ask(prompt)

        except (RateLimitError, OverloadedError):
            if retry == max_retries:
                raise

            capped = min(delay, max_delay)

            if jitter:
                capped = capped * (0.5 + 0.5 * jitter())
                
            sleep(capped)
            delay *= 2
                
                
def ask_all(llm, prompts, **kwargs):
    """Run every prompt with backoff, preserving order. A bad request is None; a provider that stays busy stops the batch."""
    results = []

    for prompt in prompts:
        try:
            result = ask_with_backoff(llm, prompt, **kwargs)
            results.append(result)

        except (RateLimitError, OverloadedError):
            raise

        except APIError:
            results.append(None)

    return results
