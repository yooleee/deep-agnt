def call_with_retry(fn, max_attempts=3, base_delay=1.0):
    """Call fn(), retrying transient failures with exponential backoff.

    Re-raise the last exception once max_attempts is exhausted.
    """
    for attempt in range(max_attempts):

        try:
            result = fn()
            return result

        except (RateLimitError, TimeoutError, ServerError) as e:
            #print(f"Exception occurred because of {e}")
            #print(f"Exception type: {type(e).__name__}")

            if attempt == max_attempts - 1:
                raise

            delay = base_delay * (2**attempt)
            sleep(delay)

            
