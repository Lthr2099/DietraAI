from pymongo import MongoClient


client = MongoClient("mongodb://localhost:27017")
db = client["dietraai"]

ingredients_collection = db["ingredients"]


def calculate_recipe_nutrition(recipe: dict) -> dict:
    """
    Calculate realistic nutrition values based on:
    - ingredient quantities
    - calories_per_unit
    - protein_per_unit
    - price_per_unit
    """

    total_calories = 0.0
    total_protein = 0.0
    total_cost = 0.0

    for item in recipe.get("ingredients", []):
        ingredient_id = item["ingredient_id"]
        quantity = item["quantity"]

        ingredient = ingredients_collection.find_one(
            {"_id": ingredient_id},
            {"_id": 0}
        )

        if not ingredient:
            continue

        total_calories += quantity * ingredient.get("calories_per_unit", 0)
        total_protein += quantity * ingredient.get("protein_per_unit", 0)
        total_cost += quantity * ingredient.get("price_per_unit", 0)

    return {
        "calories": round(total_calories, 2),
        "protein": round(total_protein, 2),
        "total_cost": round(total_cost, 2)
    }
