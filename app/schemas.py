from pydantic import BaseModel, Field


class RecipeCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    cuisine: str
    ingredients: list[str]
    instructions: str
    servings: int = Field(gt=0)


class Recipe(RecipeCreate):
    id: int
