import math

def validate_numeric(value: float, field_name: str) -> None:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{field_name} must be a numeric value")

    if not math.isfinite(value):
        raise ValueError(f"{field_name} must be a finite number")
    