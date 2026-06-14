# 🤖 Self-Writing AI Agent

An autonomous coding agent that writes, tests, fixes, and ships code by itself — a mini version of Devin AI / GitHub Copilot Workspace.

## 📸 Screenshots

![Benchmark Stats](screenshot1.png)

![All Tasks Passed](screenshot2.png)

## 🏆 Benchmark Results
- ✅ Passed: 20/20 tasks
- 📈 Pass Rate: 100%
- 🔁 Fully autonomous — no human intervention

## 🧠 How It Works
1. Give it a task in plain English
2. AI writes the Python code
3. Runs its own unit tests
4. If tests fail, reads the error and fixes itself
5. Repeats until tests pass
6. Automatically opens a GitHub PR with the passing code

## 🛠️ Tech Stack
- **Groq API** (Llama 3.3 70B) — code generation
- **pytest** — automated testing
- **GitHub API** — automatic PR creation
- **Python** — agent loop and sandbox

## 🚀 Run It Yourself

Install dependencies:
```bash
pip install -r requirements.txt
```

Run a single task:
```bash
python main.py "write a function that reverses a string"
```

Run full benchmark:
```bash
python benchmark/runner.py
```

## 📁 Project Structure
ai-agent/

├── agent/

│   ├── loop.py          # Core agent loop

│   ├── sandbox.py       # Safe code execution

│   ├── github_pr.py     # Auto PR creation

│   └── prompts.py       # AI prompts

├── benchmark/

│   ├── tasks.json       # 20 coding tasks

│   └── runner.py        # Benchmark runner

├── dashboard/

│   └── index.html       # Results dashboard

└── main.py              # Entry point

## 🔑 Setup
1. Clone this repo
2. Install dependencies: `pip install -r requirements.txt`
3. Create a `.env` file in the root folder:
GROQ_API_KEY=your_groq_key

GITHUB_TOKEN=your_github_token

GITHUB_REPO=yourusername/your-repo
4. Run: `python main.py "your task here"`

## 💡 Inspired By
- Cognition's Devin AI
- GitHub Copilot Workspace