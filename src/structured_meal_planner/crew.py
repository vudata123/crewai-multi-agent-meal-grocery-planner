"""Crew definition for the structured meal and grocery planner."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any

from crewai import Agent, Crew, LLM, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import SerperDevTool

from .models import GroceryShoppingPlan, MealPlan


@CrewBase
class StructuredMealPlannerCrew:
    """Five-agent sequential workflow adapted from the tutorial notebook."""

    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    def __init__(self, model: str | None = None, verbose: bool = True) -> None:
        self.model = model or "openai/gpt-4o-mini"
        self.verbose = verbose
        if not os.getenv("OPENAI_API_KEY"):
            raise RuntimeError(
                "OPENAI_API_KEY is required. Copy .env.example to .env and add your key."
            )
        self.llm = LLM(model=self.model, temperature=0.2)

    @staticmethod
    def _search_tool() -> SerperDevTool:
        if not os.getenv("SERPER_API_KEY"):
            raise RuntimeError(
                "SERPER_API_KEY is required for recipe and price research. "
                "Copy .env.example to .env and add your key."
            )
        return SerperDevTool()

    @agent
    def meal_planner(self) -> Agent:
        return Agent(
            config=self.agents_config["meal_planner"],  # type: ignore[index]
            tools=[self._search_tool()],
            llm=self.llm,
            verbose=self.verbose,
            allow_delegation=False,
        )

    @agent
    def shopping_organizer(self) -> Agent:
        return Agent(
            config=self.agents_config["shopping_organizer"],  # type: ignore[index]
            tools=[],
            llm=self.llm,
            verbose=self.verbose,
            allow_delegation=False,
        )

    @agent
    def budget_advisor(self) -> Agent:
        return Agent(
            config=self.agents_config["budget_advisor"],  # type: ignore[index]
            tools=[self._search_tool()],
            llm=self.llm,
            verbose=self.verbose,
            allow_delegation=False,
        )

    @agent
    def leftover_manager(self) -> Agent:
        return Agent(
            config=self.agents_config["leftover_manager"],  # type: ignore[index]
            tools=[],
            llm=self.llm,
            verbose=self.verbose,
            allow_delegation=False,
        )

    @agent
    def summary_agent(self) -> Agent:
        return Agent(
            config=self.agents_config["summary_agent"],  # type: ignore[index]
            tools=[],
            llm=self.llm,
            verbose=self.verbose,
            allow_delegation=False,
        )

    @task
    def meal_planning_task(self) -> Task:
        return Task(
            config=self.tasks_config["meal_planning_task"],  # type: ignore[index]
            output_pydantic=MealPlan,
        )

    @task
    def shopping_task(self) -> Task:
        return Task(
            config=self.tasks_config["shopping_task"],  # type: ignore[index]
            context=[self.meal_planning_task()],
            output_pydantic=GroceryShoppingPlan,
        )

    @task
    def budget_task(self) -> Task:
        return Task(
            config=self.tasks_config["budget_task"],  # type: ignore[index]
            context=[self.meal_planning_task(), self.shopping_task()],
        )

    @task
    def leftover_task(self) -> Task:
        return Task(
            config=self.tasks_config["leftover_task"],  # type: ignore[index]
            context=[self.meal_planning_task(), self.shopping_task(), self.budget_task()],
        )

    @task
    def summary_task(self) -> Task:
        return Task(
            config=self.tasks_config["summary_task"],  # type: ignore[index]
            context=[
                self.meal_planning_task(),
                self.shopping_task(),
                self.budget_task(),
                self.leftover_task(),
            ],
        )

    @crew
    def crew(self) -> Crew:
        Path("output").mkdir(parents=True, exist_ok=True)
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=self.verbose,
        )

    def kickoff(self, inputs: dict[str, Any]) -> Any:
        """Run the complete workflow with validated user inputs."""
        required = {"meal_name", "servings", "budget", "dietary_restrictions", "cooking_skill"}
        missing = required.difference(inputs)
        if missing:
            raise ValueError(f"Missing required inputs: {', '.join(sorted(missing))}")
        if int(inputs["servings"]) < 1:
            raise ValueError("servings must be at least 1")
        return self.crew().kickoff(inputs=inputs)
