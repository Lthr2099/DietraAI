from pymongo import MongoClient

# Connexion MongoDB
client = MongoClient("mongodb://localhost:27017")
db = client["dietraai"]
recipes_collection = db["recipes"]

def parse_ingredients(ingredients_str):
    """
    Convert:
    'ingredient_eggs:200|ingredient_onion:50'
    -> [
        { 'ingredient_id': 'ingredient_eggs', 'quantity': 200 },
        { 'ingredient_id': 'ingredient_onion', 'quantity': 50 }
    ]
    """
    ingredients = []

    for part in ingredients_str.split("|"):
        ingredient_id, quantity = part.split(":")
        ingredients.append({
            "ingredient_id": ingredient_id,
            "quantity": int(quantity)
        })

    return ingredients

def parse_tags(tags_str):
    """
    Convert:
    'protein,quick'
    -> ['protein', 'quick']
    """
    return [tag.strip() for tag in tags_str.split(",") if tag.strip()]

def convert_recipes():
    recipes = recipes_collection.find()

    for recipe in recipes:
        updated_fields = {}

        # Convert ingredients if needed
        if isinstance(recipe.get("ingredients"), str):
            updated_fields["ingredients"] = parse_ingredients(
                recipe["ingredients"]
            )

        # Convert tags if needed
        if isinstance(recipe.get("tags"), str):
            updated_fields["tags"] = parse_tags(recipe["tags"])

        if updated_fields:
            recipes_collection.update_one(
                {"_id": recipe["_id"]},
                {"$set": updated_fields}
            )
            print(f"✔ Updated recipe: {recipe['name']}")

    print("✅ Recipe conversion completed.")

if __name__ == "__main__":
    convert_recipes()
