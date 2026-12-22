def is_retryable(error):
    status = getattr(error, 'status', None)

    if status == 429 or status == 529:
        return True

    return False


def backoff_delay(attempt, base=0.5):
    return base * 2 ** attempt


def retry_after(headers):
    if headers is None:
        return None

    if headers.get("Retry-After") is None:
        return None

    try:
        return int(headers["Retry-After"])
    except ValueError:
        return None


def call_with_retry(fn, attempts=4, base=0.5, sleep=time.sleep):
    for attempt in range(attempts):
        try:
            result = fn()
            return result

        except APIError as e:
            if attempt == attempts - 1 or not is_retryable(e):
                raise

            sleep(backoff_delay(attempt, base))
