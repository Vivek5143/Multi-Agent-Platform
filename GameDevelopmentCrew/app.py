import os
import re
from dotenv import load_dotenv

from crewai import Agent, Task, Crew, Process, LLM
from crewai_tools import SerperDevTool

# Load environment variables
load_dotenv()

google_api_key = os.getenv("GOOGLE_API_KEY")
serper_api_key = os.getenv("SERPER_API_KEY")

missing_vars = [
    var_name
    for var_name, value in (
        ("GOOGLE_API_KEY", google_api_key),
        ("SERPER_API_KEY", serper_api_key),
    )
    if not value
]

if missing_vars:
    raise EnvironmentError(
        "Missing required environment variables: "
        + ", ".join(missing_vars)
    )

# Initialize LLM
llm = LLM(
    model="ollama/qwen3",
    base_url="http://localhost:11434"
)

# Initialize Serper Tool
search_tool = SerperDevTool()

# Agent 1: Game Designer
game_designer = Agent(
    role="Creative Game Designer",
    goal="Come up with fun, feasible game concepts and detailed mechanics based on user idea",
    backstory=(
        "You are an experienced game designer. "
        "You excel at turning vague ideas into clear, exciting game designs including: "
        "- core loop, rules, win/lose conditions "
        "- basic entities (player, enemies, items) "
        "- controls and feel "
        "Keep it simple enough to implement in pure Python + Pygame in one file."
    ),
    verbose=True,
    llm=llm
)

# Agent 2: Senior Python Game Developer
senior_engineer = Agent(
    role="Senior Python Game Developer",
    goal="Write clean, working Python code (using Pygame) for the described game",
    backstory=(
        "You are a senior software engineer specialized in Python game development with Pygame. "
        "You write structured, readable code with: "
        "- Proper game loop, event handling, drawing "
        "- Comments explaining key parts "
        "- Error handling where needed "
        "You always produce a complete, runnable .py file."
    ),
    verbose=True,
    llm=llm,
    tools=[search_tool]
)

# Agent 3: QA Engineer
qa_engineer = Agent(
    role="QA Engineer & Code Reviewer",
    goal="Test, review, and improve the code for bugs, playability, and completeness",
    backstory=(
        "You are a meticulous QA engineer and code reviewer. "
        "You carefully check: "
        "- Does the code run without errors? "
        "- Does it implement ALL the designed features? "
        "- Is it fun/playable? Any obvious balance issues? "
        "- Code style, variable names, comments "
        "Suggest fixes or small improvements and output the FINAL improved code."
    ),
    verbose=True,
    llm=llm
)

# Task 1: Design
task_design = Task(
    description=(
        "Create a game design document based on the user's game idea: {game_idea}\n"
        "3. Keep scope small (one level, basic mechanics)\n\n"
        "Output format:\n"
        "## Game Design Document\n"
        "- Title: ...\n"
        "- Genre: ...\n"
        "- Objective: ...\n"
        "- Controls: ...\n"
        "- Entities: ...\n"
        "- Mechanics: ..."
    ),
    expected_output="A clear markdown Game Design Document",
    agent=game_designer
)

# Task 2: Code
task_code = Task(
    description=(
        "Using the game design from the previous task\n"
        "Write a COMPLETE, standalone Python script using Pygame that implements the game.\n"
        "- Include import pygame, sys, random (if needed)\n"
        "- Full game loop, init, events, update, draw\n"
        "- Make it runnable with python game.py\n"
        "- Add simple comments\n"
        "- The main game loop must be exposed in the python code, it should not be inside any function like main\n"
        "- Final answer MUST be ONLY the Python code and Instructions on how to play the game"
    ),
    expected_output="A complete runnable Pygame Python script",
    agent=senior_engineer,
    context=[task_design]
)

# Task 3: Review
task_review = Task(
    description=(
        "Review the Python code from the previous task.\n"
        "1. Check for syntax/runtime errors\n"
        "2. Verify it matches the design document\n"
        "3. Test mentally: does it have init, loop, quit handling, drawing?\n"
        "4. Suggest fixes/improvements if needed\n"
        "5. Output the FINAL, improved, ready-to-run code\n"
        "Your final answer MUST be ONLY the complete Python code along with the instructions on how to play the game"
    ),
    expected_output="Final polished, runnable Pygame Python script and instructions on how to play the game",
    agent=qa_engineer,
    context=[task_design, task_code]
)

# Assemble Crew
crew = Crew(
    agents=[
        game_designer,
        senior_engineer,
        qa_engineer
    ],
    tasks=[
        task_design,
        task_code,
        task_review
    ],
    process=Process.sequential,
    verbose=True
)

# Game Idea
game_idea = os.getenv(
    "GAME_IDEA",
    "A fun endless runner where a character jumps over obstacles"
)

# Execute Crew
result = crew.kickoff(
    inputs={
        "game_idea": game_idea
    }
)

text = result.raw if hasattr(result, "raw") else str(result)

match = re.search(r"```python\s*(.*?)```", text, re.DOTALL)

if match:
    with open("game.py", "w", encoding="utf-8") as f:
        f.write(match.group(1))