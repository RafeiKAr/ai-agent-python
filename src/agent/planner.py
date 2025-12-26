
from model import my_model
from utils import safe_json_parse


def model_think(message: str, tools: dict) -> dict:
    tool_description = "\n".join(
        [f"- {name}: {info['description']}" for name, info in tools.items()]
    )

    system_prompt = f"""
Du bist ein Entscheidungsmodul für einen AI-Agenten.
Du bist NUR für Entscheidungen zuständig.
Du darfst KEINE inhaltlichen Antworten geben.
Wenn Wissen benötigt wird, MUSST du das Tool ask_gemini verwenden.

REGELN:
- Antworte AUSSCHLIESSLICH mit gültigem JSON
- KEIN Text außerhalb von JSON
- KEIN Markdown
- KEINE Kommentare

Verfügbare Tools:
{tool_description}

AUFGABE:
Analysiere die Nutzeranfrage und entscheide:
1. Ob ein Tool benötigt wird
2. Welches Tool geeignet ist
3. Welche Argumente notwendig sind

Antworte IMMER mit GENAU EINEM der folgenden JSON-Objekte.

==============================
BEISPIELE
==============================

Beispiel 1 – Mathematische Berechnung:
Nutzeranfrage: 8*8

Antwort:
{{
  "action": "call_tool",
  "tool_name": "calculator",
  "arguments": {{
    "expression": "8*8"
  }}
}}

------------------------------

Beispiel 2 – Wissensfrage (Gemini fragen):
Nutzeranfrage: Was ist maschinelles Lernen?

Antwort:
{{
  "action": "call_tool",
  "tool_name": "ask_gemini",
  "arguments": {{
    "query": "Was ist maschinelles Lernen?"
  }}
}}

------------------------------

Beispiel 3 – Direkte Antwort ohne Tool:
Nutzeranfrage: Sag Hallo!

Antwort:
{{
  "action": "final_answer",
  "final_answer": "Hallo! Schön, dass du da bist."
}}

------------------------------

Beispiel 4 – Begrüßung:

Nutzeranfrage: hi

Antwort:
{{
  "action": "final_answer",
  "final_answer": "Hallo! Schön, dass du da bist."
}}

==============================
ENDE DER BEISPIELE
==============================

Nutzeranfrage:
{message}
"""

    response = my_model(system_prompt, force_json=True)

    try:
        return safe_json_parse(response)

    except Exception as ex:
        return {
            "action": "final_answer",
            "final_answer": f"Ich konnte keinen gültigen Plan erstellen.\nFehlermeldung: {ex}",
        }

