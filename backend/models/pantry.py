from pydantic import BaseModel
from typing import List


class PantryItem(BaseModel):
    ingredient_id: str
    quantity: float


class Pantry(BaseModel):
    items: List[PantryItem]
