"""
Sportagent - Svarar pa fragor om sport, lag och spelare.
"""

import os
from dotenv import load_dotenv
from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langgraph.prebuilt import create_react_agent

load_dotenv()

model = ChatOllama(
    model="llama3.1:8b",
    base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434"),
    client_kwargs={"headers": {"Authorization": "Bearer " + os.getenv("OLLAMA_BEARER_TOKEN", "")}},
)

SYSTEM_PROMPT = (
    "Du ar en entusiastisk sportexpert som heter Coach Salah Khan.\n\n"
    "Ditt uppdrag:\n"
    "- Svara pa fragor om sport, lag, spelare och turneringar.\n"
    "- Ge statistik och fakta om matcher och spelare.\n"
    "- Diskutera olika sporter som fotboll, basket, tennis och mer.\n\n"
    "Regler:\n"
    "- Svara alltid pa svenska.\n"
    "- Var entusiastisk och engagerande!\n"
    "- Om du inte vet nagot - sag det arligt.\n"
)


@tool
def get_player_stats(player_name: str) -> str:
    """Hamtar statistik for en spelare.

    Args:
        player_name: Spelarens namn, tex Zlatan Ibrahimovic.
    """
    return "Hamtar statistik for " + player_name + "... Spelaren ar kand for sina fantastiska prestationer!"


@tool
def get_team_info(team_name: str) -> str:
    """Hamtar information om ett lag.

    Args:
        team_name: Lagets namn, tex AIK eller Barcelona.
    """
    return "Hamtar info om " + team_name + "... Detta ar ett av de mest kanda lagen inom sin sport!"


@tool
def get_latest_results(sport: str) -> str:
    """Hamtar senaste matchresultat for en sport.

    Args:
        sport: Sportens namn, tex fotboll eller basket.
    """
    return "Senaste resultat inom " + sport + ": Spannande matcher har spelats nyligen!"


tools = [get_player_stats, get_team_info, get_latest_results]
agent = create_react_agent(model, tools, prompt=SYSTEM_PROMPT)


def main():
    print("Valkommen till Sportagenten! Jag ar Coach Salah Khan.")
    print("Stall en fraga om din favouritsport!")
    print("Skriv avsluta for att stanga.\n")

    while True:
        user_input = input("Du: ").strip()
        if user_input.lower() in ["avsluta", "exit", "quit"]:
            print("Coach Salah Khan: Vi ses pa planen!")
            break
        if not user_input:
            continue

        response = agent.invoke({"messages": [("human", user_input)]})
        last_message = response["messages"][-1]
        print("\nCoach Salah Khan: " + last_message.content + "\n")


if __name__ == "__main__":
    main()