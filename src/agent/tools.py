
from model import my_model


def calculator(expression):

    print("Running Tool: Calculator")
    try:
        return f"das_Ergebnis: {str(eval(expression))}"

    except Exception as e:
        return f"\n{expression} ist nicht gültig!\n{str(e)}"


def ask_gemini(query: str) -> str:
    print("Running Tool: Ask_Gemini")
    return my_model(query, force_json=False)


TOOLS = {
    "ask_gemini": {
        "func" : ask_gemini,
        "description" : "Sucht nach Informationen zu eingegebene Frage nach!",
    },
    "calculator": {
        "func" : calculator,
        "description" : "Berechnet mathematische Ausdrücke!"
    }
}
