from src.utils.validation import validate_numeric


def calculate_revenue_growth(
    current_revenue: float,
    previous_revenue: float
) -> float:
    validate_numeric(current_revenue, "current_revenue")
    validate_numeric(previous_revenue, "previous_revenue")

    if previous_revenue <= 0:
        raise ValueError(
        "Standard revenue growth requires a positive previous revenue"
    )

    growth = (current_revenue - previous_revenue) / previous_revenue * 100

    validate_numeric(growth, "growth")

    return growth


def calculate_adjusted_revenue_change(
    current_revenue: float,
    previous_revenue: float
) -> float:
    validate_numeric(current_revenue, "current_revenue")
    validate_numeric(previous_revenue, "previous_revenue")
    
    if previous_revenue >= 0:
        raise ValueError(
        "Adjusted revenue change requires a negative previous revenue"
    )
    
    adjusted_change = ((current_revenue - previous_revenue)
    / abs(previous_revenue)* 100)

    validate_numeric(adjusted_change, "adjusted_change")

    return adjusted_change 


def calculate_absolute_revenue_change(
    current_revenue: float,
    previous_revenue: float
) -> float:
    validate_numeric(current_revenue, "current_revenue")
    validate_numeric(previous_revenue, "previous_revenue")
    
    revenue_change = current_revenue - previous_revenue
    validate_numeric(revenue_change, "revenue_change")
    
    return revenue_change