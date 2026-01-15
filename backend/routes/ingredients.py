from fastapi import APIRouter
from pymongo import MongoClient
from models.ingredient import Ingredient

router = APIRouter(prefix="/ingredients", tags=["Ingredients"])


def get_collection():
    client = MongoClient("mongodb://localhost:27017")
    return client["dietraai"]["ingredients"]


@router.post("/")
def add_ingredient(ingredient: Ingredient):
    collection = get_collection()
    data = ingredient.dict()
    data["_id"] = data.pop("id")
    collection.replace_one({"_id": data["_id"]}, data, upsert=True)
    return {"message": "Ingredient saved"}


@router.get("/")
def get_ingredients():
    collection = get_collection()
    return list(collection.find({}, {"_id": 0}))
