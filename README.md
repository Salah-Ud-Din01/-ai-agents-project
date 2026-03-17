# 🤖 AI Agents Project

> A collection of intelligent, conversational AI agents built with **LangChain**, **LangGraph** and **Ollama** — each with a unique personality, purpose and set of tools.

---

## ✨ Agents

### 🏆 Agent 1 — Sports Expert (Coach Salah Khan)
> *"Your personal sports analyst, available 24/7."*

Coach Salah Khan is an enthusiastic sports expert who answers questions about teams, players, tournaments and match results. Whether it's football, basketball or tennis — Coach has got you covered.

**Tools:**
- `get_player_stats` — Fetches stats for any player
- `get_team_info` — Gets detailed info about any team
- `get_latest_results` — Retrieves the latest match results

---

### 📚 Agent 2 — Study Assistant (Professor Henry)
> *"Learning made simple, one concept at a time."*

Professor Henry is a patient and experienced study coach who breaks down complex topics into simple explanations. He creates quizzes, flashcards and personalized study plans to help you master any subject.

**Tools:**
- `create_quiz` — Generates quiz questions on any topic
- `make_flashcard` — Creates flashcards for memorization
- `suggest_study_plan` — Builds a personalized study schedule

---

### 🎮 Agent 3 — Game Narrator (The Narrator)
> *"Every choice matters. Every consequence is real."*

The Narrator is a dramatic and immersive storyteller who guides you through a dark fantasy text adventure. Your decisions shape the story — choose wisely, or face the consequences.

**Tools:**
- `roll_dice` — Rolls dice to determine random outcomes
- `get_player_status` — Displays your health, gold and inventory
- `find_item` — Searches locations for hidden items

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| 🐍 Python 3 | Core language |
| 🦜 LangChain | Agent framework |
| 🕸️ LangGraph | Agent execution graph |
| 🦙 Ollama (llama3.1:8b) | Local LLM backend |
| 🌐 Nackademin Server | Hosted Ollama instance |

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/Salah-Ud-Din01/-ai-agents-project.git
cd -ai-agents-project
```

### 2. Create and activate virtual environment
```bash
python -m venv .venv
source .venv/Scripts/activate  # Windows
source .venv/bin/activate       # Mac/Linux
```

### 3. Install dependencies
```bash
pip install langchain langchain-ollama langgraph python-dotenv
```

### 4. Create your `.env` file
```bash
OLLAMA_BASE_URL=your-ollama-server-url
OLLAMA_BEARER_TOKEN=your-token-here
```

---

## ▶️ Running the Agents

```bash
# Sports Expert
python -m agents.sport_agent.sport_agent

# Study Assistant
python -m agents.study_agent.study_agent

# Game Narrator
python -m agents.game_agent.game_agent
```

---

## 📁 Project Structure

```
ai-agents-project/
│
├── agents/
│   ├── sport_agent/
│   │   └── sport_agent.py      # Coach Salah Khan
│   ├── study_agent/
│   │   └── study_agent.py      # Professor Henry
│   └── game_agent/
│       └── game_agent.py       # The Narrator
│
├── .env                        # API credentials (not committed)
├── .gitignore
└── README.md
```

---

## 👨‍💻 Author

Built with ❤️ by **Salah Ud Din** as part of the AI Agents course at **Nackademin**.

---

> *"The best way to learn AI is to build with it."*