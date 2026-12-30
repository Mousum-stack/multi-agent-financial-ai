import pytest

from src.agents.basic_graph import financial_trends_node


@pytest.mark.parametrize(
    "current_revenue, previous_revenue, expected_absolute_change, expected_percentage_change, expected_calculation_type",
    [
        (150, 100, 50, 50.0, "standard_growth"),
        (80, 100, -20, -20.0, "standard_growth"),
        (100, 100, 0, 0.0, "standard_growth"),
        (-50, -100, 50, 50.0, "adjusted_change"),
        (-200, -100, -100, -100.0, "adjusted_change"),
        (-100, -100, 0, 0.0, "adjusted_change"),
        (100, 0, 100, None, "unavailable"),
        (0, 0, 0, None, "unavailable"),
    ]
)
def test_financial_trends_node_valid_inputs(
    current_revenue,
    previous_revenue,
    expected_absolute_change,
    expected_percentage_change,
    expected_calculation_type
):
    # Arrange
    state = {
        "revenue": current_revenue,
        "previous_revenue": previous_revenue
    }

    # Act
    result = financial_trends_node(state)
    trends = result["financial_trends"]

    # Assert absolute revenue change
    assert trends["absolute_revenue_change"] == pytest.approx(
        expected_absolute_change
    )

    # Assert percentage change
    if expected_percentage_change is None:
        assert trends["percentage_change"] is None
    else:
        assert trends["percentage_change"] == pytest.approx(
            expected_percentage_change
        )

    # Assert calculation type
    assert trends["calculation_type"] == expected_calculation_type


@pytest.mark.parametrize(
    "current_revenue, previous_revenue",
    [
        # Invalid string inputs
        ("150", 100),
        (150, "100"),

        # Invalid boolean inputs
        (True, 100),
        (150, False),

        # Invalid None inputs
        (None, 100),
        (150, None),

        # Invalid NaN inputs
        (float("nan"), 100),
        (150, float("nan")),

        # Invalid infinity inputs
        (float("inf"), 100),
        (150, float("-inf")),

        # Calculation overflow
        (1e308, -1e308),
    ]
)
def test_financial_trends_node_invalid_inputs(
    current_revenue,
    previous_revenue
):
    # Arrange
    state = {
        "revenue": current_revenue,
        "previous_revenue": previous_revenue
    }

    # Act and Assert
    with pytest.raises(ValueError):
        financial_trends_node(state)