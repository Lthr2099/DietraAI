GOAL_TO_NUTRIENTS = {
    "muscle_gain": {
        "nutrient": "protein",
        "min_amount": 30,
        "reason": "supports muscle maintenance and growth"
    },
    "weight_loss": {
        "nutrient": "protein",
        "min_amount": 20,
        "reason": "improves satiety and helps control appetite"
    },
    "balanced": {
        "nutrient": "protein",
        "min_amount": 15,
        "reason": "supports general health and energy balance"
    }
}


def explain_goal_alignment(goal: str, nutrition: dict) -> str:
    goal_data = GOAL_TO_NUTRIENTS.get(goal)

    if not goal_data:
        return "No specific nutritional goal was provided."

    nutrient = goal_data["nutrient"]
    min_amount = goal_data["min_amount"]
    reason = goal_data["reason"]

    amount = nutrition.get(f"total_{nutrient}", 0)

    if amount < min_amount:
        return (
            f"This recipe provides {amount}g of {nutrient}, "
            f"which is below the recommended amount for your goal."
        )

    return (
        f"This recipe supports your goal of {goal.replace('_', ' ')} "
        f"because it provides {amount}g of {nutrient}, which {reason}."
    )
