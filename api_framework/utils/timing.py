from collections.abc import Callable
from time import perf_counter
from typing import TypeVar


Result = TypeVar("Result")


def measure_execution_time(operation: Callable[[], Result]) -> tuple[Result, float]:
    started_at = perf_counter()
    result = operation()
    elapsed_ms = (perf_counter() - started_at) * 1000
    return result, elapsed_ms