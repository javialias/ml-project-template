from collections.abc import Iterable


def mean(values: Iterable[float]) -> float:
    values = list(values)
    if not values:
        raise ValueError("values must not be empty")
    return sum(values) / len(values)
