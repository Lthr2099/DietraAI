from fastapi import APIRouter
from pymongo import MongoClient
from models.recipe import Recipe

router = APIRouter(prefix="/recipes", tags=["Recipes"])


def get_collection():
    client = MongoClient("mongodb://localhost:27017")
    return client["dietraai"]["recipes"]


@router.post("/")
def add_recipe(recipe: Recipe):
    collection = get_collection()
    data = recipe.dict()
    data["_id"] = data.pop("id")
    collection.replace_one({"_id": data["_id"]}, data, upsert=True)
    return {"message": "Recipe saved"}


@router.get("/")
def get_recipes():
    collection = get_collection()
    return list(collection.find({}, {"_id": 0}))
