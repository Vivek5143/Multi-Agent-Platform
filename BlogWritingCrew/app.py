import os
from dotenv import load_dotenv
from crewai import Agent, LLM, Task, Crew, Process

load_dotenv()

llm = LLM(
    model="ollama/qwen3",
    base_url="http://localhost:11434"
)

content_strategist = Agent(
    role="Creative Content Strategist",
    goal="Come up with engaging, well-structured blog post ideas and outlines based on user topic",
    backstory=(
        "You are an experienced content strategist. "
        "You excel at turning vague topics into clear, compelling blog post plans including: "
        "- catchy title, hook, and key sections "
        "- target audience and tone "
        "- SEO-friendly structure "
        "Keep it focused enough to write as a single, complete blog post."
    ),
    verbose=True,
    llm=llm
)

blog_writer = Agent(
    role="Senior Blog Writer",
    goal="Write a complete, engaging, and well-formatted blog post based on the content plan",
    backstory=(
        "You are a senior content writer specialized in creating engaging blog posts. "
        "You write structured, readable content with: "
        "- Compelling introduction with a hook "
        "- Well-organized sections with subheadings "
        "- Examples, analogies, and actionable takeaways "
        "You always produce a complete, publish-ready blog post."
    ),
    verbose=True,
    llm=llm
)

editor = Agent(
    role="Editor & Proofreader",
    goal="Review, edit, and polish the blog post for grammar, clarity, and engagement",
    backstory=(
        "You are a meticulous editor and proofreader. "
        "You carefully check: "
        "- Grammar, spelling, and punctuation errors "
        "- Does the content match the planned outline? "
        "- Is the tone consistent and engaging throughout? "
        "- Flow, readability, and transitions between sections "
        "Suggest improvements and output the FINAL polished blog post."
    ),
    verbose=True,
    llm=llm
)

task_plan = Task(
    description=(
        "Take the user's blog topic: {blog_topic} "
        "1. Clarify and expand it into an engaging blog post plan "
        "2. Describe: title, target audience, tone, key sections "
        "3. Keep scope focused (one main idea, 5-7 sections) "
        "Output format: "
        "## Blog Post Plan "
        "- Title: ... "
        "- Target Audience: ... "
        "- Tone: ... "
        "- Hook: ..."
    ),
    expected_output="A blog post plan with title, audience, tone and hook",
    agent=content_strategist
)

task_write = Task(
    description=(
        "Using the blog post plan from the previous task "
        "Write a COMPLETE, publish-ready blog post. "
        "- Include a compelling title and introduction "
        "- Use subheadings for each section "
        "- Add examples, analogies, or data points where relevant "
        "- End with a strong conclusion and call-to-action "
        "- Final answer MUST be ONLY the complete blog post in markdown format"
    ),
    expected_output="A complete, well-formatted blog post in markdown",
    agent=blog_writer,
    context=[task_plan]
)

task_edit = Task(
    description=(
        "Review the blog post from the previous task. "
        "1. Check for grammar, spelling, and punctuation errors "
        "2. Verify it matches the content plan "
        "3. Check flow, readability, and tone consistency "
        "4. Suggest fixes/improvements if needed "
        "5. Output the FINAL, polished, publish-ready blog post "
        "Your final answer MUST be ONLY the complete blog post in markdown format"
    ),
    expected_output="Final polished, publish-ready blog post in markdown",
    agent=editor,
    context=[task_plan, task_write]
)

crew = Crew(
    agents=[content_strategist, blog_writer, editor],
    tasks=[task_plan, task_write, task_edit],
    process=Process.sequential,
    verbose=True
)

blog_topic = "Why every developer should learn prompt engineering in 2026"

result = crew.kickoff(
    inputs={"blog_topic": blog_topic}
)

print(result)