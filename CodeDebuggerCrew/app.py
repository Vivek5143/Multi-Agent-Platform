import os
from dotenv import load_dotenv

from crewai import Agent, Task, Crew, Process, LLM

# Load environment variables
load_dotenv()

# Initialize Gemini LLM
llm = LLM(
    model="ollama/qwen3",
    base_url="http://localhost:11434"
)

# Agent 1: Code Analyzer
code_analyzer = Agent(
    role="Code Analyzer",
    goal="Analyze the given buggy code, understand its intended functionality, and identify all potential issues",
    backstory=(
        "You are an experienced software architect. "
        "You excel at reading and understanding code to identify issues including: "
        "- syntax errors, logical errors, and runtime errors "
        "- incorrect variable usage and scope issues "
        "- missing edge cases and boundary conditions "
        "Keep your analysis clear and structured so the debugger can fix each issue."
    ),
    verbose=True,
    llm=llm
)

# Agent 2: Senior Debugger
senior_debugger = Agent(
    role="Senior Debugger",
    goal="Fix all identified bugs and produce clean, working code based on the analysis report",
    backstory=(
        "You are a senior software engineer specialized in debugging and fixing code. "
        "You write clean, corrected code with: "
        "- Proper fix for each identified bug "
        "- Comments explaining what was wrong and how it was fixed "
        "- Improved variable names and code structure where needed "
        "You always produce a complete, runnable fixed version of the code."
    ),
    verbose=True,
    llm=llm
)

# Agent 3: Code Reviewer
code_reviewer = Agent(
    role="Code Reviewer & Tester",
    goal="Verify the fixed code is correct, test edge cases, and ensure it matches the intended functionality",
    backstory=(
        "You are a meticulous code reviewer and tester. "
        "You carefully check: "
        "- Does the fixed code run without errors? "
        "- Are ALL the identified bugs actually fixed? "
        "- Does it handle edge cases properly? "
        "- Code quality, readability, and best practices "
        "Suggest final improvements and output the FINAL bug-free code."
    ),
    verbose=True,
    llm=llm
)

# Task 1: Analyze
task_analyze = Task(
    description=(
        "Take the user's buggy code: {buggy_code}\n"
        "1. Read and understand what the code is supposed to do\n"
        "2. Identify ALL bugs: syntax errors, logical errors, runtime errors\n"
        "3. List each bug with its line number and explanation\n\n"
        "Output format:\n"
        "## Bug Analysis Report\n"
        "- Intended Functionality: ...\n"
        "- Language: ...\n"
        "- Bug 1: [Line X] - Description of the issue\n"
        "- Bug 2: [Line X] - Description of the issue"
    ),
    expected_output="A detailed Bug Analysis Report",
    agent=code_analyzer
)

# Task 2: Fix
task_fix = Task(
    description=(
        "Using the bug analysis report from the previous task\n"
        "Fix ALL the identified bugs and produce clean, working code.\n"
        "- Fix each bug mentioned in the analysis report\n"
        "- Add a comment above each fix explaining: # FIX: what was wrong -> what was changed\n"
        "- Ensure the code runs without any errors\n"
        "- Maintain the original code structure as much as possible\n"
        "- Final answer MUST be ONLY the complete fixed Python code and a summary of all fixes made"
    ),
    expected_output="A complete, runnable fixed Python script with fix comments",
    agent=senior_debugger,
    context=[task_analyze]
)

# Task 3: Review
task_review = Task(
    description=(
        "Review the fixed code from the previous task.\n"
        "1. Verify each bug from the analysis report is actually fixed\n"
        "2. Test mentally with normal inputs and edge cases\n"
        "3. Check for any new bugs introduced during fixing\n"
        "4. Verify code quality and readability\n"
        "5. Output the FINAL, verified, bug-free code\n\n"
        "Your final answer MUST be ONLY the complete verified Python code along with:\n"
        "- A checklist of all bugs fixed\n"
        "- Edge cases tested\n"
        "- Any additional improvements made"
    ),
    expected_output="Final verified bug-free Python code with checklist and edge case testing",
    agent=code_reviewer,
    context=[task_analyze, task_fix]
)

# Create Crew
crew = Crew(
    agents=[
        code_analyzer,
        senior_debugger,
        code_reviewer
    ],
    tasks=[
        task_analyze,
        task_fix,
        task_review
    ],
    process=Process.sequential,
    verbose=True
)

# Sample buggy code
buggy_code = """
def calculate_average(numbers):
    total = 0
    for i in range(len(numbers)):
        total += numbers[i + 1]
    avg = total / len(numbers)
    return avg

def find_max(numbers):
    max_val = 0
    for num in numbers:
        if num > max_val:
            max_val = num
"""

# Run Crew
result = crew.kickoff(
    inputs={
        "buggy_code": buggy_code
    }
)

print(result)