import math 
from src.agents.basic_graph import (
    analysis_node,
    classify_profitability,
    classify_debt,
    classify_liquidity
)
import pytest

@pytest.mark.parametrize(
    "current_ratio, expected_status",
    [
        (0.8, "Potential liquidity concern"),
        (1.0, "Moderate liquidity"),
        (1.49, "Moderate liquidity"),
        (1.5, "Healthy liquidity"),
        (2.0, "Healthy liquidity"),
        (2.01, "Strong liquidity"),
    ]
    )

def test_liquidity_classification(current_ratio, expected_status):

    sample_state = {
        "company": "NVIDIA",
        "analysis": "Research completed for NVIDIA.",
        "financial_metrics": {
            "net_profit_margin": 15.0,
            "debt_ratio": 50.0,
            "current_ratio": current_ratio
        }
    }

    result = analysis_node(sample_state)

    assert expected_status in result["analysis"]
    

@pytest.mark.parametrize(
    "net_profit_margin, expected_status",
    [
        (-10, "Loss-making"),
        (0, "Low Profitability"),
        (4.99, "Low Profitability"),
        (5, "Moderate Profitability"),
        (14.99, "Moderate Profitability"),
        (15, "Strong Profitability"),
    ]
    )

def test_profitability_classification(net_profit_margin, expected_status):
    sample_state = {
            "company": "NVIDIA",
            "analysis": "Research completed for NVIDIA.",
            "financial_metrics": {
                "net_profit_margin": net_profit_margin,
                "debt_ratio": 50.0,
                "current_ratio": 2.0
            }
    }
    
    result = analysis_node(sample_state)
    
    assert expected_status in result["analysis"]


@pytest.mark.parametrize(
    "debt_ratio, expected_status",
    [
        (29.99, "Low debt risk"),
        (30, "Moderate debt risk"),
        (49.99, "Moderate debt risk"),
        (50, "High debt risk"),
        (69.99, "High debt risk"),
        (70, "Very high debt risk"),
    ]
)
    
def test_debt_classification(debt_ratio, expected_status):
    sample_state = {
            "company": "NVIDIA",
            "analysis": "Research completed for NVIDIA.",
            "financial_metrics": {
                "net_profit_margin": 15.0,
                "debt_ratio": debt_ratio,
                "current_ratio": 2.0
            }
    }
    
    result = analysis_node(sample_state)
    
    assert expected_status in result["analysis"]    
    
@pytest.mark.parametrize(
    "net_profit_margin, expected_status",
    [
        (-10, "Loss-making"),
        (0, "Low Profitability"),
        (4.99, "Low Profitability"),
        (5, "Moderate Profitability"),
        (14.99, "Moderate Profitability"),
        (15, "Strong Profitability"),
    ]
)
def test_classify_profitability(net_profit_margin, expected_status):
    result = classify_profitability(net_profit_margin)

    assert result == expected_status
    
@pytest.mark.parametrize(
    "debt_ratio, expected_status",
    [
        (29.99, "Low debt risk"),
        (30, "Moderate debt risk"),
        (49.99, "Moderate debt risk"),
        (50, "High debt risk"),
        (69.99, "High debt risk"),
        (70, "Very high debt risk"),
    ]
)
def test_classify_debt(debt_ratio, expected_status):
    result = classify_debt(debt_ratio)

    assert result == expected_status

@pytest.mark.parametrize(
    "current_ratio, expected_status",
    [
        (0.8, "Potential liquidity concern"),
        (1.0, "Moderate liquidity"),
        (1.49, "Moderate liquidity"),
        (1.5, "Healthy liquidity"),
        (2.0, "Healthy liquidity"),
        (2.01, "Strong liquidity"),
    ]
)
def test_classify_liquidity(current_ratio, expected_status):
    result = classify_liquidity(current_ratio)

    assert result == expected_status
    
@pytest.mark.parametrize(
    "invalid_value",
    ["50", True, None]
)
def test_classify_profitability_rejects_invalid_values(invalid_value):
    with pytest.raises(ValueError):
        classify_profitability(invalid_value)


@pytest.mark.parametrize(
    "invalid_value",
    ["50", True, None]
)
def test_classify_debt_rejects_invalid_values(invalid_value):
    with pytest.raises(ValueError):
        classify_debt(invalid_value)
    
    
@pytest.mark.parametrize(
    "invalid_value",
    ["2.0", True, None]
)
def test_classify_liquidity_rejects_invalid_values(invalid_value):
    with pytest.raises(ValueError):
        classify_liquidity(invalid_value)
           
@pytest.mark.parametrize(
    "invalid_value",
    [
        float("nan"),
        float("inf"),
        float("-inf")
    ]
)
def test_classify_profitability_rejects_non_finite_values(invalid_value):
    with pytest.raises(ValueError, match="must be a finite number"):
        classify_profitability(invalid_value)
        
        
@pytest.mark.parametrize(
    "invalid_value",
    [
        float("nan"),
        float("inf"),
        float("-inf")
    ]
)
def test_classify_debt_rejects_non_finite_values(invalid_value):
    with pytest.raises(ValueError, match="must be a finite number"):
        classify_debt(invalid_value)


@pytest.mark.parametrize(
    "invalid_value",
    [
        float("nan"),
        float("inf"),
        float("-inf")
    ]
)
def test_classify_liquidity_rejects_non_finite_values(invalid_value):
    with pytest.raises(ValueError, match="must be a finite number"):
        classify_liquidity(invalid_value)