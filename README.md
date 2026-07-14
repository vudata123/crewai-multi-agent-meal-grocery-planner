# CrewAI Multi-Agent Meal & Grocery Planner

A five-agent CrewAI application that researches a meal, creates an organized grocery list, checks the budget, suggests ways to use leftovers, and compiles a complete planning guide.

## Overview

The project demonstrates a sequential multi-agent workflow with specialized roles, structured Pydantic outputs, YAML configuration, web search, and command-line execution. It is designed as a clean portfolio project for agentic AI and Python development.

## Features

- Five specialized CrewAI agents
- Recipe and grocery-price research with Serper Search
- Structured meal and shopping outputs with Pydantic
- Budget analysis and ingredient substitutions
- Leftover storage and reuse recommendations
- YAML-based agent and task configuration
- Command-line interface, tests, and linting configuration

## Architecture / Workflow

```text
User Input
    |
    v
Meal Planner
    |
    v
Shopping Organizer
    |
    v
Budget Advisor
    |
    v
Leftover Manager
    |
    v
Report Compiler
    |
    v
Complete Meal & Grocery Guide
```

The agents run with `Process.sequential`. Each downstream task receives relevant results from earlier tasks through CrewAI task context.

## Project Structure

```text
crewai-multi-agent-meal-grocery-planner/
├── examples/
│   └── sample_inputs.json
├── output/
│   └── .gitkeep
├── src/
│   └── structured_meal_planner/
│       ├── config/
│       │   ├── agents.yaml
│       │   └── tasks.yaml
│       ├── __init__.py
│       ├── crew.py
│       ├── main.py
│       └── models.py
├── tests/
│   ├── test_config.py
│   └── test_models.py
├── .env.example
├── .gitignore
├── pyproject.toml
└── README.md
```

The repository name uses hyphens, while the importable Python package remains `structured_meal_planner` to preserve stable imports and avoid unnecessary changes to the core implementation.

## Installation

Requirements:

- Python 3.10, 3.11, or 3.12
- OpenAI API key
- Serper API key

```bash
git clone https://github.com/YOUR_USERNAME/crewai-multi-agent-meal-grocery-planner.git
cd crewai-multi-agent-meal-grocery-planner
python -m venv .venv
```

Activate the virtual environment.

**Windows PowerShell**

```powershell
.venv\Scripts\Activate.ps1
```

**macOS/Linux**

```bash
source .venv/bin/activate
```

Install the project:

```bash
python -m pip install --upgrade pip
pip install -e ".[dev]"
```

## Configuration

Create a local `.env` file from the template.

**Windows PowerShell**

```powershell
Copy-Item .env.example .env
```

**macOS/Linux**

```bash
cp .env.example .env
```

Add your real API keys:

```env
OPENAI_API_KEY=your_openai_api_key
SERPER_API_KEY=your_serper_api_key
```

Do not commit `.env` to GitHub.

## Environment Variables

| Variable | Required | Purpose |
|---|---:|---|
| `OPENAI_API_KEY` | Yes | Authenticates the OpenAI language model used by the agents. |
| `SERPER_API_KEY` | Yes | Enables recipe and grocery-price web research through `SerperDevTool`. |


## Usage

Run the installed command:

```bash
meal-grocery-planner --meal "Chicken Stir Fry" --servings 4 --budget '$25' --restriction "no nuts" --restriction "low sodium" --skill beginner
```

Windows PowerShell multiline command:

```powershell
meal-grocery-planner --meal "Chicken Stir Fry" --servings 4 --budget '$25' `
  --restriction "no nuts" --restriction "low sodium" --skill beginner
```

You can also run the module directly:

```bash
python -m structured_meal_planner.main --meal "Quinoa Buddha Bowl" --servings 2 --budget '$20' --restriction vegetarian --skill intermediate
```

Generated files are written to the `output/` directory.

## Example

```python
from dotenv import load_dotenv
from structured_meal_planner import StructuredMealPlannerCrew

load_dotenv()

result = StructuredMealPlannerCrew().kickoff(
    {
        "meal_name": "Chicken Stir Fry",
        "servings": 4,
        "budget": "$25",
        "dietary_restrictions": ["no nuts", "low sodium"],
        "cooking_skill": "beginner",
    }
)

print(result)
```

## Tests and Code Quality

```bash
pytest
ruff check .
```

The tests validate the Pydantic schemas and confirm that all five agents and tasks are defined in the YAML configuration.

## Technologies Used

- Python
- CrewAI
- CrewAI Tools
- OpenAI
- Serper Search
- Pydantic
- PyYAML
- python-dotenv
- Pytest
- Ruff
