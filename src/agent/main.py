
from utils import (
    is_greeting,
    is_math_expression,
    is_smalltalk,
    is_knowledge_question,
)
from tools import calculator, ask_gemini, TOOLS
from planner import model_think


def model_answer(tool_result):
    return f"Danke für die Nachfrage!!\n{tool_result}\n\n"


def run_agent(u_input: str) -> str:

    # step1: Nachdenken

    if is_greeting(u_input):
        return "Hallo! Schön, dass du da bist 🙂"

    if is_math_expression(u_input):
        return calculator(u_input)

    if is_smalltalk(u_input):
        return "Mir geht es gut, danke! Wie kann ich dir helfen?"

    if is_knowledge_question(u_input):
        return ask_gemini(u_input)


    plan = model_think(u_input, TOOLS)

    if plan["action"] == "call_tool":
        tool_name = plan["tool_name"]
        args = plan.get("arguments", {})

        if tool_name not in TOOLS:
            return f"Unbekanntes Tool angefordert!\n{tool_name} ist nicht gefunden!\n"

        # step2: Tool auswählen
        tool_func = TOOLS[tool_name]["func"]
        tool_result = tool_func(**args)

        return model_answer(tool_result)

    return plan.get("final_answer", "Keine Antwort verfügbar!")


if __name__ == "__main__":

    user_input = input(
        "Hallo, schön, dass du wieder da bist!\nWie kann ich dir heute helfen?\n\n"
    )
    print(run_agent(user_input))