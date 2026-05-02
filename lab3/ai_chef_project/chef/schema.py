from pydantic import BaseModel
from typing import List

class FoodItem(BaseModel):
    name: str
    calories: int

class MealAnalysis(BaseModel):
    foods: List[FoodItem]
    total_calories: int
    summary: str
    recommendations: str