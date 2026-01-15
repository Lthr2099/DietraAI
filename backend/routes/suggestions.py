from fastapi import APIRouter, Query
from services.cooking_logic import get_cookable_and_suggested_recipes

router = APIRouter(prefix="/suggestions", tags=["Suggestions"])


@router.get("/")
def meal_suggestions(
    max_missing: int = Query(0, ge=0, le=5)
):
    return get_cookable_and_suggested_recipes(max_missing=max_missing)
