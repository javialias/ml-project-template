import pytest

from ml_template.example import mean


def test_mean_computes_average() -> None:
    assert mean([1.0, 2.0, 3.0]) == 2.0


def test_mean_raises_on_empty_input() -> None:
    with pytest.raises(ValueError):
        mean([])
