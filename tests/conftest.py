import pytest

from app import main


@pytest.fixture(autouse=True)
def reset_recipes():
    """Give every test a clean, empty recipe box."""
    main.recipes.clear()
    main.next_id = 1
    yield
