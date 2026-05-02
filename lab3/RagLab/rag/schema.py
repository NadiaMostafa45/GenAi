from pydantic import BaseModel
from typing import List

class Ingredient(BaseModel):
    name: str
    status: str   # available / not_available

class Meal(BaseModel):
    name: str
    cooking_time: str
    number_of_individuals: int
    instructions: str
    ingredients: List[Ingredient]

class MealsResponse(BaseModel):
    meals: List[Meal]