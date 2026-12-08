# retrykit

A small Python retry decorator with exponential backoff and jitter. No dependencies.

```python
from retrykit import retry

@retry(attempts=4, base_delay=0.2, exceptions=(ConnectionError,))
def fetch():
    ...
```

Options: `attempts`, `base_delay`, `factor`, `max_delay`, `jitter`, `exceptions`, and an injectable `sleep` for tests.

Run tests: `pip install pytest && pytest`
