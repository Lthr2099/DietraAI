from fastapi import APIRouter
from pymongo import MongoClient
from models.pantry import Pantry

router = APIRouter(prefix="/pantry", tags=["Pantry"])


def get_collection():
    client = MongoClient("mongodb://localhost:27017")
    return client["dietraai"]["pantry"]


@router.post("/")
def update_pantry(pantry: Pantry):
    collection = get_collection()
    collection.delete_many({})
    collection.insert_one(pantry.dict())
    return {"message": "Pantry updated"}


@router.get("/")
def get_pantry():
    collection = get_collection()
    pantry = collection.find_one({}, {"_id": 0})
    return pantry or {"items": []}
