import pytest
from src.tools.financial_trends import (
    calculate_revenue_growth,
    calculate_adjusted_revenue_change,
    calculate_absolute_revenue_change,
)

@pytest.mark.parametrize(
    "current_revenue, previous_revenue, expected_growth",
    [
        (120, 100, 20.0),
        (80, 100, -20.0),
        (100, 100, 0.0),
        (0, 100, -100.0),
        (200, 100, 100.0),
        (125.5, 100, 25.5),
        (-100, 100, -200.0),
        (-50, 100, -150.0),
    ]
)

def test_calculate_revenue_growth_valid(
    current_revenue, previous_revenue, expected_growth
):
    result = calculate_revenue_growth(
        current_revenue, previous_revenue
    )

    assert result == pytest.approx(expected_growth)
    
    
@pytest.mark.parametrize(
    "current_revenue, previous_revenue",
    [
        (100, 0),
        (100, -100),
        ("100", 100),
        (100, "100"),
        (True, 100),
        (100, True),
        (None, 100),
        (100, None),
        (float("nan"), 100),
        (100, float("nan")),
        (float("inf"), 100),
        (100, float("inf")),
        (float("-inf"), 100),
        (100, float("-inf")),
        (1e308, 1e-308),
    ]
)
def test_calculate_revenue_growth_invalid(
    current_revenue, previous_revenue
):
    with pytest.raises(ValueError):
        calculate_revenue_growth(
            current_revenue, previous_revenue
        )
        
@pytest.mark.parametrize(
    "current_revenue, previous_revenue, expected_change",
    [
        (-50, -100, 50.0),
        (100, -100, 200.0),
        (-200, -100, -100.0),
        (-100, -100, 0.0),
        (0, -100, 100.0),
        (-75.5, -100, 24.5),
    ]
)
def test_calculate_adjusted_revenue_change_valid(
    current_revenue,
    previous_revenue,
    expected_change
):
    result = calculate_adjusted_revenue_change(
        current_revenue,
        previous_revenue
    )

    assert result == pytest.approx(expected_change)
    
@pytest.mark.parametrize(
    "current_revenue, previous_revenue",
    [
        (100, 0),
        (100, 100),
        ("100", -100),
        (100, "-100"),
        (True, -100),
        (100, True),
        (None, -100),
        (100, None),
        (float("nan"), -100),
        (100, float("nan")),
        (float("inf"), -100),
        (100, float("inf")),
        (float("-inf"), -100),
        (100, float("-inf")),
        (1e308, -1e-308),
    ]
)
def test_calculate_adjusted_revenue_change_invalid(
    current_revenue,
    previous_revenue
):
    with pytest.raises(ValueError):
        calculate_adjusted_revenue_change(
            current_revenue,
            previous_revenue
        )

@pytest.mark.parametrize(
    "current_revenue, previous_revenue",
    [
        ("100", 100),
        (100, "100"),
        (True, 100),
        (100, True),
        (None, 100),
        (100, None),
        (float("nan"), 100),
        (100, float("nan")),
        (float("inf"), 100),
        (100, float("inf")),
        (float("-inf"), 100),
        (100, float("-inf")),
        (1e308, -1e308),
    ]
)
def test_calculate_absolute_revenue_change_invalid(
    current_revenue,
    previous_revenue
):
    with pytest.raises(ValueError):
        calculate_absolute_revenue_change(
            current_revenue,
            previous_revenue
        )
            

@pytest.mark.parametrize(
    "current_revenue, previous_revenue, expected_change",
    [
        (120, 100, 20.0),
        (80, 100, -20.0),
        (100, 100, 0.0),
        (0, 100, -100.0),
        (200, 100, 100.0),
        (125.5, 100, 25.5),
        (-100, 100, -200.0),
        (-50, 100, -150.0),
        (100, 0, 100.0),
        (-50, -100, 50.0),
        (-200, -100, -100.0),
        (100, -100, 200.0),
        (0, 0, 0.0),
        (-100, 0, -100.0),
    ]
)
def test_calculate_absolute_revenue_change_valid(
    current_revenue,
    previous_revenue,
    expected_change
):
    result = calculate_absolute_revenue_change(
    current_revenue,
    previous_revenue
    )
    
    assert result == pytest.approx(expected_change)