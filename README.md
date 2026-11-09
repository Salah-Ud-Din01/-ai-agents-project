# 🤖 AI Agents with LangGraph and Ollama

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?logo=langchain&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-ReAct%20agent-1C3C3C)
![Ollama](https://img.shields.io/badge/Ollama-llama3.1%3A8b-000000?logo=ollama&logoColor=white)

Three **tool-calling AI agents** that run on a self-hosted LLM (`llama3.1:8b` via Ollama), each with its own
persona, system prompt and set of Python tools. Built to learn how an agent decides **when to call a tool,
which one, and with which arguments**, and how to keep it in character.

| Agent | Persona | Tools |
| --- | --- | --- |
| 🎮 **Game Narrator** | *The Narrator*, a dark fantasy text adventure | `roll_dice`, `find_item`, `get_player_status` |
| 📚 **Study Assistant** | *Professor Henry*, explains one concept at a time | `create_quiz`, `make_flashcard`, `suggest_study_plan` |
| 🏆 **Sports Expert** | *Coach Salah Khan*, talks teams and players | `get_player_stats`, `get_team_info`, `get_latest_results` |

> Course project in *AI Agents* at Nackademin (MLOps25). The agents answer in Swedish.

## 🔄 How it works

```mermaid
flowchart LR
    U((User)) -- message --> A[ReAct agent<br/>LangGraph]
    A -- prompt + tool schemas --> L[llama3.1:8b<br/>Ollama server]
    L -- "tool call, e.g. roll_dice(sides=20)" --> A
    A --> T[Python tool]
    T -- result --> A
    A -- final answer --> U
```

1. Each agent is built with LangGraph's `create_react_agent(model, tools, prompt=SYSTEM_PROMPT)`.
2. Tools are plain Python functions with `@tool`. Their **type hints and docstrings become the schema** the LLM sees, so they are written carefully (`sides: int = 6`, *"Number of sides, e.g. 6, 10 or 20"*).
3. The model runs on a remote Ollama server. The URL and a bearer token come from `.env`, never from the code.
4. The agent loops: the LLM either answers or requests a tool, the tool runs, and the result goes back to the LLM.

## 🎲 Tools with real game logic

The Narrator's tools change the story with real randomness, so outcomes are not decided by the LLM alone:

```python
@tool
def roll_dice(sides: int = 6) -> str:
    """Roll a die to decide random events."""
    result = random.randint(1, sides)
    if result == sides:   outcome = "critical success"
    elif result == 1:     outcome = "critical failure"
    else:                 outcome = "normal result"
    ...
```

The system prompt tells the Narrator to roll for every attack, end each scene with exactly three numbered choices,
and end the game when health reaches 0.

## 🚀 Quick start

```bash
git clone https://github.com/Salah-Ud-Din01/-ai-agents-project.git
cd -ai-agents-project
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install langchain-core langchain-ollama langgraph python-dotenv
```

Create a `.env` file (it is git-ignored):

```bash
OLLAMA_BASE_URL=http://localhost:11434   # or your Ollama server
OLLAMA_BEARER_TOKEN=                     # only needed for a protected server
```

Run an agent:

```bash
python -m agents.game_agent.game_agent     # The Narrator
python -m agents.study_agent.study_agent   # Professor Henry
python -m agents.sport_agent.sport_agent   # Coach Salah Khan
```

Running locally? `ollama pull llama3.1:8b` and leave `OLLAMA_BASE_URL` at the default.

## 🧠 Design decisions

- **One agent, one job.** Three small agents with focused prompts and three tools each are easier to test and keep in character than one agent with nine tools.
- **Prompt rules the model can follow.** Concrete rules ("always end with exactly 3 numbered choices", "explain one concept at a time") work better with an 8B model than vague instructions.
- **Secrets in `.env`.** The server URL and token are loaded with `python-dotenv` and have safe defaults, so the code runs against a local Ollama without changes.

## 🚧 Current limitations

Being honest about where the project is today:

- **No conversation memory yet.** Each turn sends only the latest message, so the Narrator does not remember earlier choices. The fix is LangGraph's `MemorySaver` checkpointer with a `thread_id`.
- **The sports and study tools are placeholders.** They return fixed text so the tool-calling flow can be tested; they do not fetch real data or generate real quizzes yet.

## 🔭 What I would improve next

- Add **memory** with a checkpointer, so a game or study session carries over between turns.
- Connect the sports tools to a **real API** and let the study tools ask the LLM to generate structured quizzes.
- Add `requirements.txt` and **tests** that check tool outputs and that the agent calls the right tool for a given question.
- Put the three agents behind one **router agent** that picks the right expert.

## 🗂️ Project structure

```
agents/
├── game_agent/game_agent.py     # The Narrator: roll_dice, find_item, get_player_status
├── study_agent/study_agent.py   # Professor Henry: quiz, flashcard, study plan
└── sport_agent/sport_agent.py   # Coach Salah Khan: player, team, results
```
