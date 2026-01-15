def explain_budget_alignment(budget: float, cost: float) -> str:
    if budget <= 0:
        return "No budget constraint was specified."

    if cost <= budget:
        return (
            f"The total cost of this recipe is {cost} MAD, "
            f"which fits within your budget of {budget} MAD."
        )

    return (
        f"The total cost of this recipe is {cost} MAD, "
        f"which exceeds your budget of {budget} MAD."
    )
