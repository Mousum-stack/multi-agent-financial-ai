from src.agents.basic_graph import analysis_node
import pytest


def test_healthy_liquidity_classification():

    sample_state = {
        "company": "NVIDIA",
        "analysis": "Research completed for NVIDIA.",
        "financial_metrics": {
            "net_profit_margin": 15.0,
            "debt_ratio": 50.0,
            "current_ratio": 2.0
        }
    }

    result = analysis_node(sample_state)

    assert "Healthy liquidity" in result["analysis"]
    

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