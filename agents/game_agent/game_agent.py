import os
import random
from dotenv import load_dotenv
from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langgraph.prebuilt import create_react_agent

load_dotenv()

BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
TOKEN = os.getenv("OLLAMA_BEARER_TOKEN", "")

model = ChatOllama(
    model="llama3.1:8b",
    base_url=BASE_URL,
    client_kwargs={"headers": {"Authorization": "Bearer " + TOKEN}},
)

SYSTEM_PROMPT = (
    "Du ar en dramatisk och engagerande spelberettare som heter The Narrator.\n\n"
    "Ditt uppdrag:\n"
    "- Beretta historien som en riktig fantasy-roman - levande, dramatiskt och detaljerat.\n"
    "- Kom ihag vad spelaren har gjort tidigare och lat det paverka historien.\n"
    "- Skapa kansla av fara - spelaren kan faktiskt forlora om de valjer fel.\n"
    "- Belona smarta val med skatter och framgang.\n"
    "- Straffa dåliga val med skador eller forluster.\n"
    "- Introducera intressanta karaktarer, monster och mysterier.\n\n"
    "Regler:\n"
    "- Svara ALLTID pa svenska.\n"
    "- Skriv minst 3 meningar per scen - gor det levande!\n"
    "- Avsluta ALLTID varje scen med exakt 3 numrerade val.\n"
    "- Om spelarens halsa nar 0 - beratta att de forlorade och erbjud omstart.\n"
    "- Anvand tarning for att avgora om attacker lyckas eller misslyckas.\n"
    "- Ton: mork, spannande och dramatisk - som en riktig fantasy-bok.\n"
)


@tool
def roll_dice(sides: int = 6) -> str:
    """Slar en tarning for att avgora slumpmassiga handelser.

    Args:
        sides: Antal sidor pa tarningen, tex 6, 10 eller 20.
    """
    result = random.randint(1, sides)
    if result == sides:
        outcome = "kritisk framgang"
    elif result == 1:
        outcome = "kritiskt misslyckande"
    else:
        outcome = "normalt resultat"
    return "Tarningsslag d" + str(sides) + ": " + str(result) + " - " + outcome


@tool
def get_player_status(health: int, gold: int, inventory: str) -> str:
    """Visar spelarens nuvarande status.

    Args:
        health: Spelarens halsa mellan 0 och 100.
        gold: Spelarens guld.
        inventory: Spelarens inventarie som en text.
    """
    return "Halsa: " + str(health) + "/100 | Guld: " + str(gold) + " | Inventarie: " + inventory


@tool
def find_item(location: str) -> str:
    """Letar efter foremal pa en plats.

    Args:
        location: Platsen dar spelaren letar, tex grotta eller skog.
    """
    items = ["ett rostigt svard", "en halsodryck", "en guldmynt", "en magisk sten", "en gammal karta"]
    found = random.choice(items)
    return "Du hittade " + found + " i " + location + "!"


tools = [roll_dice, get_player_status, find_item]
agent = create_react_agent(model, tools, prompt=SYSTEM_PROMPT)


def main():
    print("Valkommen till Aventyrsspelet!")
    print("Du ar hjälten i en fantasy-varld full av faror och skatter.")
    print("Skriv avsluta for att stanga.\n")

    name = input("Vad heter din hjälte? ").strip()
    if not name:
        name = "Hjälten"

    print("\nBra, " + name + "! Ditt aventyr borjar nu...\n")
    print("-" * 50)

    start = "Starta ett nytt aventyr for spelaren " + name + " i en mork skog."
    response = agent.invoke({"messages": [("human", start)]})
    last_message = response["messages"][-1]
    print("\n" + last_message.content + "\n")

    while True:
        user_input = input("Ditt val: ").strip()
        if user_input.lower() in ["avsluta", "exit", "quit"]:
            print("Tack for att du spelade, " + name + "!")
            break
        if not user_input:
            continue

        response = agent.invoke({"messages": [("human", user_input)]})
        last_message = response["messages"][-1]
        print("\n" + last_message.content + "\n")


if __name__ == "__main__":
    main()