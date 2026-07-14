from pathlib import Path

import yaml


def test_yaml_contains_five_agents_and_tasks() -> None:
    root = Path(__file__).parents[1] / "src" / "structured_meal_planner" / "config"
    agents = yaml.safe_load((root / "agents.yaml").read_text(encoding="utf-8"))
    tasks = yaml.safe_load((root / "tasks.yaml").read_text(encoding="utf-8"))
    assert set(agents) == {
        "meal_planner",
        "shopping_organizer",
        "budget_advisor",
        "leftover_manager",
        "summary_agent",
    }
    assert set(tasks) == {
        "meal_planning_task",
        "shopping_task",
        "budget_task",
        "leftover_task",
        "summary_task",
    }
