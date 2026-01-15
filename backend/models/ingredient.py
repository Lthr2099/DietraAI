from pydantic import BaseModel
from typing import List


class Ingredient(BaseModel):
    id: str
    name: str
    unit: str
    calories_per_unit: float
    protein_per_unit: float
    price_per_unit: float  # MAD
    tags: List[str] = []
