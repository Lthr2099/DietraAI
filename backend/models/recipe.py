from pydantic import BaseModel
from typing import List


class RecipeIngredient(BaseModel):
    ingredient_id: str
    quantity: float


class Recipe(BaseModel):
    id: str
    name: str
    ingredients: List[RecipeIngredient]
    tags: List[str] = []
    estimated_time_min: int
