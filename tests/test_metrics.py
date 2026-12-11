
from mtra.metrics import (
    calculate_rate,
    calculate_stability,
    calculate_efficiency
)


def test_calculate_rate():
    assert calculate_rate(10, 10) == 100
    assert calculate_rate(5, 10) == 50


def test_calculate_stability():
    result = calculate_stability([2, 2, 2, 2, 2])

    assert result["score"] == 100


def test_calculate_efficiency():
    score = calculate_efficiency(
        tool_average=5,
        best_average=4
    )

    assert score == 80
