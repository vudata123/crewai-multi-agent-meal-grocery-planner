"""Command-line entry point."""

from __future__ import annotations

import argparse
import os

from dotenv import load_dotenv

from .crew import StructuredMealPlannerCrew


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate a structured meal and grocery plan with CrewAI.")
    parser.add_argument("--meal", default="Chicken Stir Fry", help="Meal to plan")
    parser.add_argument("--servings", type=int, default=4, help="Number of servings")
    parser.add_argument("--budget", default="$25", help="Total grocery budget")
    parser.add_argument("--restriction", action="append", default=[], help="Dietary restriction; repeat as needed")
    parser.add_argument("--skill", choices=["beginner", "intermediate", "advanced"], default="beginner")
    parser.add_argument("--model", default=None, help="OpenAI model identifier (default: openai/gpt-4o-mini)")
    parser.add_argument("--quiet", action="store_true", help="Reduce CrewAI console output")
    return parser.parse_args()


def main() -> None:
    load_dotenv()
    args = parse_args()
    restrictions = args.restriction or ["no nuts", "low sodium"]
    planner = StructuredMealPlannerCrew(model=args.model, verbose=not args.quiet)
    result = planner.kickoff(
        {
            "meal_name": args.meal,
            "servings": args.servings,
            "budget": args.budget,
            "dietary_restrictions": restrictions,
            "cooking_skill": args.skill,
        }
    )
    print("\nComplete meal planning guide\n")
    print(result)


if __name__ == "__main__":
    main()
