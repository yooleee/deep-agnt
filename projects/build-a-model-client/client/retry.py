def is_retryable(error):
    status = getattr(error, 'status', None)
    if status == 429 or status == 529:
        return True

    return False


def backoff_delay(attempt, base=0.5, cap=8.0):
    return min(base * 2 ** attempt, cap)


import time


def call_with_retry(fn, attempts=4, base=0.5, sleep=time.sleep):
    
    for attempt in range(attempts):
        
        try:
            return fn()

        except Exception as e:
            if attempt == attempts - 1 or not is_retryable(e):
                raise

            delay = backoff_delay(attempt, base)
            sleep(delay)
