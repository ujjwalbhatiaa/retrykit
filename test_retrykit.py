import pytest

from retrykit import retry


def test_succeeds_after_failures():
    calls = []

    @retry(attempts=3, sleep=lambda s: None)
    def flaky():
        calls.append(1)
        if len(calls) < 3:
            raise ValueError("no")
        return "ok"

    assert flaky() == "ok"
    assert len(calls) == 3


def test_raises_last_error():
    @retry(attempts=2, sleep=lambda s: None)
    def bad():
        raise KeyError("x")

    with pytest.raises(KeyError):
        bad()


def test_backoff_delays_grow_and_cap():
    delays = []

    @retry(attempts=5, base_delay=1, factor=2, max_delay=3, jitter=0,
           sleep=delays.append)
    def bad():
        raise RuntimeError

    with pytest.raises(RuntimeError):
        bad()
    assert delays == [1, 2, 3, 3]


def test_only_listed_exceptions_retry():
    calls = []

    @retry(attempts=3, exceptions=(ValueError,), sleep=lambda s: None)
    def f():
        calls.append(1)
        raise TypeError

    with pytest.raises(TypeError):
        f()
    assert len(calls) == 1
