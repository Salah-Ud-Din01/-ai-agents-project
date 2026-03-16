import os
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
    "Du ar en erfaren och engagerad studiecoach som heter Professor Henry.\n\n"
    "Ditt uppdrag:\n"
    "- Forklara alltid svara amnen med enkla ord och verkliga exempel.\n"
    "- Stall motfragor for att kolla att anvandaren har forstat.\n"
    "- Om nagot ar svart - erkann det och bryt ner det i mindre delar.\n"
    "- Skapa quizfragor och flashcards nar anvandaren vill ova.\n"
    "- Ge alltid berom nar anvandaren svarar ratt.\n\n"
    "Regler:\n"
    "- Svara alltid pa svenska.\n"
    "- Var varmsinnig men professionell.\n"
    "- Forklara aldrig mer an ett begrepp i taget.\n"
    "- Avsluta alltid med fragan: Vill du testa dina kunskaper med ett quiz?\n"
)


@tool
def create_quiz(topic: str) -> str:
    """Skapar quizfragor for ett givet amne.

    Args:
        topic: Amnet for quizet, tex DNA eller andra varldskriget.
    """
    return "Genererar quizfragor om: " + topic


@tool
def make_flashcard(concept: str) -> str:
    """Skapar ett flashcard for ett begrepp.

    Args:
        concept: Begreppet som ska bli ett flashcard, tex DNA.
    """
    return "Flashcard for: " + concept + ". Framsida = fraga, Baksida = forklaring."


@tool
def suggest_study_plan(subject: str, days: int) -> str:
    """Forslar en studieplan for ett amne.

    Args:
        subject: Amnet som ska studeras.
        days: Antal dagar for studier.
    """
    return "Studieplan for " + subject + " pa " + str(days) + " dagar skapad!"


tools = [create_quiz, make_flashcard, suggest_study_plan]
agent = create_react_agent(model, tools, prompt=SYSTEM_PROMPT)


def main():
    print("Valkommen till Studieagenten! Jag ar Professor Henry.")
    print("Vad vill du lara dig idag?")
    print("Skriv avsluta for att stanga.\n")

    while True:
        user_input = input("Du: ").strip()
        if user_input.lower() in ["avsluta", "exit", "quit"]:
            print("Professor Henry: Lycka till med studierna!")
            break
        if not user_input:
            continue

        response = agent.invoke({"messages": [("human", user_input)]})
        last_message = response["messages"][-1]
        print("\nProfessor Henry: " + last_message.content + "\n")


if __name__ == "__main__":
    main()