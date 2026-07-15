from fastapi import FastAPI, HTTPException, status

from app.schemas import Recipe, RecipeCreate

app = FastAPI(title="Recipe Box API")

recipes: list[Recipe] = []
next_id = 1


@app.post("/recipes", response_model=Recipe, status_code=status.HTTP_201_CREATED)
def create_recipe(payload: RecipeCreate) -> Recipe:
    global next_id
    recipe = Recipe(id=next_id, **payload.model_dump())
    recipes.append(recipe)
    next_id += 1
    return recipe


@app.get("/recipes/{recipe_id}", response_model=Recipe)
def get_recipe(recipe_id: int) -> Recipe:
    for recipe in recipes:
        if recipe.id == recipe_id:
            return recipe
    raise HTTPException(status_code=404, detail="Recipe not found")


@app.put("/recipes/{recipe_id}", response_model=Recipe)
def update_recipe(recipe_id: int, payload: RecipeCreate) -> Recipe:
    for index, recipe in enumerate(recipes):
        if recipe.id == recipe_id:
            updated = Recipe(id=recipe_id, **payload.model_dump())
            recipes[index] = updated
            return updated
    raise HTTPException(status_code=404, detail="Recipe not found")


@app.delete("/recipes/{recipe_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_recipe(recipe_id: int) -> None:
    for index, recipe in enumerate(recipes):
        if recipe.id == recipe_id:
            recipes.pop(index)
            return
    raise HTTPException(status_code=404, detail="Recipe not found")
