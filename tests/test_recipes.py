from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_create_recipe_returns_201():
    payload = {
        "title": "Kerala sambar",
        "cuisine": "kerala",
        "ingredients": ["toor dal", "drumstick", "tamarind"],
        "instructions": "Cook dal, add vegetables and spices.",
        "servings": 4,
    }
    response = client.post("/recipes", json=payload)
    assert response.status_code == 201
    assert response.json()["title"] == "Kerala sambar"
