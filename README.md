# 🤖 Multi-Agent AI Projects with CrewAI

This repository contains four AI-powered multi-agent applications built using **CrewAI**, where specialized agents collaborate sequentially to solve different real-world tasks. Each project demonstrates agent orchestration, context passing, and autonomous task execution using Large Language Models (LLMs).

## 📂 Projects

### 1. 🎮 Game Development Crew

Automatically designs, develops, and reviews a complete 2D Pygame prototype from a simple game idea.

#### Agents

* **Creative Game Designer** – Creates the game concept and mechanics.
* **Senior Python Game Developer** – Generates a complete Pygame implementation.
* **QA Engineer & Code Reviewer** – Reviews and improves the generated game.

#### Features

* Converts a one-line idea into a playable game
* Generates a Game Design Document
* Produces complete Pygame source code
* Reviews and validates the implementation
* Can automatically save generated code as a Python file

---

### 2. 📝 Blog Writing Crew

Generates a publish-ready blog article from a simple topic using collaborative AI agents.

#### Agents

* **Creative Content Strategist** – Plans title, audience, tone, and structure.
* **Senior Blog Writer** – Writes the complete blog post.
* **Editor & Proofreader** – Reviews grammar, readability, and flow.

#### Features

* SEO-friendly blog planning
* Complete markdown blog generation
* Automatic editing and proofreading
* Well-structured publish-ready content

---

### 3. 🐞 Code Debugger Crew

Analyzes buggy Python code, fixes issues, and verifies correctness through multiple AI agents.

#### Agents

* **Code Analyzer** – Detects syntax, runtime, and logical errors.
* **Senior Debugger** – Produces corrected code with explanations.
* **Code Reviewer & Tester** – Verifies fixes and checks edge cases.

#### Features

* Automatic bug detection
* Clean code generation
* Fix explanations
* Final verification and testing
* Edge case analysis

---

### 4. 📱 Instagram Reel Script Crew

Creates viral Instagram Reel scripts optimized for engagement and audience retention.

#### Agents

* **Content Ideation Specialist** – Generates viral content concepts.
* **Reel Script Writer** – Produces shot-by-shot scripts with timings.
* **Engagement Optimizer** – Adds captions, hashtags, and posting strategies.

#### Features

* Viral reel concept generation
* Scene-by-scene script writing
* Optimized captions
* Hashtag recommendations
* Posting time suggestions
* Call-to-action optimization

---

# 🛠️ Tech Stack

* Python
* CrewAI
* Google Gemini / Ollama
* CrewAI Tools
* Pygame
* Python Dotenv

# 📦 Installation

```bash
git clone <repository-url>
cd <project-folder>

python -m venv venv

# Windows
venv\Scripts\activate

# Linux / macOS
source venv/bin/activate

pip install -r requirements.txt
```

# 🔑 Environment Variables

Create a `.env` file:

```env
GOOGLE_API_KEY=your_google_api_key
SERPER_API_KEY=your_serper_api_key
```

If using Ollama:

```python
llm = LLM(
    model="ollama/qwen3:latest",
    base_url="http://127.0.0.1:11434"
)
```

# ▶️ Run

```bash
python app.py
```

# 🧠 Workflow

```
User Input
      │
      ▼
Agent 1 (Planning / Analysis)
      │
      ▼
Agent 2 (Generation / Development)
      │
      ▼
Agent 3 (Review / Optimization)
      │
      ▼
 Final Output
```

# 📁 Project Structure

```
├── app.py
├── .env
├── requirements.txt
├── README.md
└── generated_outputs/
```

# 🚀 Future Improvements

* Streamlit or Gradio UI
* Memory-enabled agents
* Multi-modal support
* Automatic file generation
* Human-in-the-loop approval
* Parallel agent execution
* Vector database integration
* MCP server support

# 👨‍💻 Author

**Vivek Dalvi**

Built as part of learning and experimenting with **CrewAI**, **LLMs**, and **Agentic AI workflows**.
