"""Structured Meal & Grocery Planner powered by CrewAI."""

from typing import TYPE_CHECKING, Any

from .models import GroceryItem, GroceryShoppingPlan, MealPlan, ShoppingCategory

if TYPE_CHECKING:
    from .crew import StructuredMealPlannerCrew


def __getattr__(name: str) -> Any:
    """Lazily import CrewAI components so model-only utilities remain lightweight."""
    if name == "StructuredMealPlannerCrew":
        from .crew import StructuredMealPlannerCrew

        return StructuredMealPlannerCrew
    raise AttributeError(name)


__all__ = [
    "StructuredMealPlannerCrew",
    "GroceryItem",
    "GroceryShoppingPlan",
    "MealPlan",
    "ShoppingCategory",
]
