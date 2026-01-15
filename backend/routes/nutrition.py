from fastapi import APIRouter, HTTPException
from pymongo import MongoClient
from services.nutrition_logic import calculate_recipe_nutrition

router = APIRouter(prefix="/nutrition", tags=["Nutrition"])


def get_recipes_collection():
    client = MongoClient("mongodb://localhost:27017")
    return client["dietraai"]["recipes"]


@router.get("/recipes/{recipe_id}")
def get_recipe_nutrition(recipe_id: str):
    recipes = get_recipes_collection()
    recipe = recipes.find_one({"_id": recipe_id})

    if not recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")

    nutrition = calculate_recipe_nutrition(recipe)

    return {
        "recipe": recipe["name"],
        "nutrition": nutrition
    }
