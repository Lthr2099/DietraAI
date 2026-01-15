from pymongo import MongoClient

from services.graph_builder import build_knowledge_graph
from services.nutrition_logic import calculate_recipe_nutrition
from services.gemini_service import generate_llm_answer


client = MongoClient("mongodb://localhost:27017")
db = client["dietraai"]

recipes_collection = db["recipes"]
pantry_collection = db["pantry"]


def graph_rag_answer(
    question: str,
    user_goal: str | None = None,
    max_budget: float | None = None
):
    graph = build_knowledge_graph()

    pantry_doc = pantry_collection.find_one({})
    pantry_items = pantry_doc.get("items", []) if pantry_doc else []

    pantry_ids = {item["ingredient_id"] for item in pantry_items}

    selected_recipes = []
    explanations = []

    for recipe in recipes_collection.find({}, {"_id": 0}):
        recipe_ingredient_ids = {
            ing["ingredient_id"] for ing in recipe.get("ingredients", [])
        }

        missing = recipe_ingredient_ids - pantry_ids

        nutrition = calculate_recipe_nutrition(recipe)

        if max_budget is not None and nutrition["total_cost"] > max_budget:
            continue

        selected_recipes.append({
            "name": recipe["name"],
            "nutrition": nutrition,
            "missing": list(missing)
        })

        explanation = (
            f"{recipe['name']} provides "
            f"{nutrition['protein']}g protein, "
            f"{nutrition['calories']} calories, "
            f"costs {nutrition['total_cost']} MAD."
        )

        if missing:
            explanation += f" Missing ingredients: {', '.join(missing)}."
        else:
            explanation += " You can cook it now with your pantry."

        explanations.append(explanation)

    context = "\n".join(explanations)

    llm_answer = generate_llm_answer(
        question=question,
        context=context
    )

    return {
        "llm_answer": llm_answer,
        "explanations": explanations
    }
