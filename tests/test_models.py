import pytest
from pydantic import ValidationError

from structured_meal_planner.models import GroceryItem, GroceryShoppingPlan, MealPlan, ShoppingCategory


def test_complete_grocery_plan_validates() -> None:
    meal = MealPlan(
        meal_name="Chicken Stir Fry",
        difficulty_level="Easy",
        servings=4,
        researched_ingredients=["chicken", "broccoli", "rice"],
    )
    item = GroceryItem(
        name="Broccoli",
        quantity="2 heads",
        estimated_price="$3-$5",
        category="Produce",
    )
    section = ShoppingCategory(section_name="Produce", items=[item], estimated_total="$3-$5")
    plan = GroceryShoppingPlan(
        total_budget="$25",
        meal_plans=[meal],
        shopping_sections=[section],
        shopping_tips=["Compare unit prices"],
    )
    assert plan.meal_plans[0].servings == 4
    assert plan.shopping_sections[0].items[0].name == "Broccoli"


def test_servings_must_be_positive() -> None:
    with pytest.raises(ValidationError):
        MealPlan(
            meal_name="Soup",
            difficulty_level="Easy",
            servings=0,
            researched_ingredients=["water"],
        )
