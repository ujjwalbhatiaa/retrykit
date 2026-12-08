"""retrykit: a small retry decorator with exponential backoff and jitter."""
import functools
import random
import time


def retry(attempts=3, base_delay=0.1, factor=2.0, max_delay=5.0,
          jitter=0.1, exceptions=(Exception,), sleep=time.sleep):
    """Retry a function when it raises one of `exceptions`.

    Waits base_delay * factor**n seconds between tries (capped at max_delay),
    plus up to `jitter` fraction of random extra time. Re-raises the last
    error once `attempts` tries are used up.
    """
    if attempts < 1:
        raise ValueError("attempts must be at least 1")

    def decorator(fn):
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            last = None
            for n in range(attempts):
                try:
                    return fn(*args, **kwargs)
                except exceptions as exc:
                    last = exc
                    if n == attempts - 1:
                        break
                    delay = min(max_delay, base_delay * factor ** n)
                    delay += delay * jitter * random.random()
                    sleep(delay)
            raise last
        return wrapper
    return decorator
