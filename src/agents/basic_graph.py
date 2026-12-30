from src.utils.validation import validate_numeric
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from src.tools.financial_metrics import calculate_financial_metrics

from src.tools.financial_trends import (
    calculate_revenue_growth,
    calculate_adjusted_revenue_change,
    calculate_absolute_revenue_change,
)

# 1. Define the state schema
class FinancialState(TypedDict):
    company: str
    revenue: float
    net_income: float
    total_assets: float
    total_liabilities: float
    current_assets: float
    current_liabilities: float
    analysis: str
    financial_metrics: dict
    previous_revenue: float
    financial_trends: dict

# 2. Define the first node
def research_node(state: FinancialState) -> dict:
    print("Research node is running...")

    company = state["company"]

    return {
        "analysis": f"Research completed for {company}."
    }

def classify_profitability(net_profit_margin: float) -> str:
    validate_numeric(net_profit_margin, "net_profit_margin")
    if net_profit_margin < 0:
        return "Loss-making"
    elif net_profit_margin < 5:
        return "Low Profitability"
    elif net_profit_margin < 15:
        return "Moderate Profitability"
    else:
        return "Strong Profitability"

def classify_debt(debt_ratio: float) -> str:
    validate_numeric(debt_ratio, "debt_ratio")
    if debt_ratio < 30:
        return "Low debt risk"
    elif debt_ratio < 50:
        return "Moderate debt risk"
    elif debt_ratio < 70:
        return "High debt risk"
    else:
        return "Very high debt risk"
    
def classify_liquidity(current_ratio: float) -> str:
    validate_numeric(current_ratio, "current_ratio")
    if current_ratio < 1.0:
        return "Potential liquidity concern"
    elif current_ratio < 1.5:
        return "Moderate liquidity"
    elif current_ratio <= 2.0:
        return "Healthy liquidity"
    else:
        return "Strong liquidity"
    
# 3. Define the second node
def analysis_node(state: FinancialState) -> dict:
    print("Analysis node is running...")

    research_result = state["analysis"]
    metrics = state["financial_metrics"]

    net_profit_margin = metrics["net_profit_margin"]

    profitability_status = classify_profitability(net_profit_margin)     
    
    debt_ratio = metrics["debt_ratio"]
    debt_status = classify_debt(debt_ratio)
    
    current_ratio = metrics["current_ratio"]
    liquidity_status = classify_liquidity(current_ratio)
                
    summary = f"""
    Financial Summary: {state["company"]}
    Profitability: {net_profit_margin}%
    Debt Position: {debt_ratio}%
    Liquidity: {current_ratio}
    Research: {research_result}
    Liquidity Status: {liquidity_status}
    Profitability Status : {profitability_status}
    Debt Status : {debt_status}
    """
    return {
        "analysis": summary
    }

def financial_metrics_node(state: FinancialState) -> dict:
    financial_data = {
        "revenue": state["revenue"],
        "net_income": state["net_income"],
        "total_assets": state["total_assets"],
        "total_liabilities": state["total_liabilities"],
        "current_assets": state["current_assets"],
        "current_liabilities": state["current_liabilities"]
    }

    metrics = calculate_financial_metrics(financial_data)

    return {
        "financial_metrics": metrics
    }
    
def financial_trends_node(state: FinancialState) -> dict:
    current_revenue = state["revenue"]
    previous_revenue = state["previous_revenue"]

    absolute_change = calculate_absolute_revenue_change(
        current_revenue,
        previous_revenue
    )

    if previous_revenue > 0:
        percentage_change = calculate_revenue_growth(
            current_revenue,
            previous_revenue
        )
        calculation_type = "standard_growth"

    elif previous_revenue < 0:
        percentage_change = calculate_adjusted_revenue_change(
            current_revenue,
            previous_revenue
        )
        calculation_type = "adjusted_change"

    else:
        percentage_change = None
        calculation_type = "unavailable"

    return {
        "financial_trends": {
            "absolute_revenue_change": absolute_change,
            "percentage_change": percentage_change,
            "calculation_type": calculation_type
        }
    }
    
# 4. Create the graph builder
graph_builder = StateGraph(FinancialState)


# 5. Register the nodes
graph_builder.add_node("research", research_node)
graph_builder.add_node("financial_metrics", financial_metrics_node)
graph_builder.add_node("financial_trends", financial_trends_node)
graph_builder.add_node("analysis", analysis_node)

# 6. Define the execution path
graph_builder.add_edge(START, "research")
graph_builder.add_edge("research", "financial_metrics")
graph_builder.add_edge("financial_metrics", "financial_trends")
graph_builder.add_edge("financial_trends", "analysis")
graph_builder.add_edge("analysis", END)



# 7. Compile the graph
graph = graph_builder.compile()


def run_financial_graph(
    company: str,
    financial_data: dict
) -> dict:

    initial_state: FinancialState = {
        "company": company,
        **financial_data,
        "analysis": "",
        "financial_metrics": {},
        "financial_trends": {}
    }

    return graph.invoke(initial_state)




# 9. Execute demonstration only when this file is run directly
if __name__ == "__main__":

    initial_state: FinancialState = {
        "company": "NVIDIA",
        "revenue": 1000000,
        "previous_revenue": 4000000,
        "net_income": 150000,
        "total_assets": 800000,
        "total_liabilities": 400000,
        "current_assets": 300000,
        "current_liabilities": 150000,
        "analysis": "",
        "financial_metrics": {},
        "financial_trends": {}
    }

    print("\n--- INVOKE ---")

    result = graph.invoke(initial_state)

    print("\nFinal result:")
    print(result)

    print("\n--- STREAM: NODE UPDATES ---")

    for update in graph.stream(initial_state, stream_mode="updates"):
        print(update)
