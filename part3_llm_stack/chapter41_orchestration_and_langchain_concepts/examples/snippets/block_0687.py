import time


def call_with_retries(operation, max_attempts=3, delay_seconds=1.0):
    """Retry a transient operation a bounded number of times."""
    if max_attempts < 1:
        raise ValueError("max_attempts must be at least 1")

    for attempt in range(1, max_attempts + 1):
        try:
            return operation()
        except TimeoutError:
            if attempt == max_attempts:
                raise
            time.sleep(delay_seconds * attempt)
