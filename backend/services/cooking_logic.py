from pymongo import MongoClient


def get_pantry_items():
    client = MongoClient("mongodb://localhost:27017")
    db = client["dietraai"]
    pantry = db["pantry"].find_one({})

    if not pantry:
        return {}

    return {
        item["ingredient_id"]: item["quantity"]
        for item in pantry.get("items", [])
    }


def get_all_recipes():
    client = MongoClient("mongodb://localhost:27017")
    db = client["dietraai"]
    return list(db["recipes"].find({}))


def analyze_recipe(recipe: dict, pantry_items: dict):
    missing = []
    available = []

    for item in recipe.get("ingredients", []):
        ingredient_id = item["ingredient_id"]
        required_qty = item["quantity"]
        available_qty = pantry_items.get(ingredient_id, 0)

        if available_qty >= required_qty:
            available.append(ingredient_id)
        else:
            missing.append({
                "ingredient_id": ingredient_id,
                "required": required_qty,
                "available": available_qty
            })

    return available, missing


def get_cookable_and_suggested_recipes(max_missing: int = 0):
    pantry_items = get_pantry_items()
    recipes = get_all_recipes()

    cookable = []
    suggested = []

    for recipe in recipes:
        available, missing = analyze_recipe(recipe, pantry_items)

        recipe_summary = {
            "recipe_id": recipe["_id"],
            "name": recipe["name"],
            "missing_ingredients": missing
        }

        if not missing:
            recipe_summary["status"] = "cookable"
            cookable.append(recipe_summary)
        elif len(missing) <= max_missing:
            recipe_summary["status"] = "suggested"
            suggested.append(recipe_summary)

    return {
        "cookable": cookable,
        "suggested": suggested
    }
