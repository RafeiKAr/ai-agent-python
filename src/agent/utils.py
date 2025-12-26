
import json, re


def safe_json_parse(text):
    match = re.search(r"\{.*\}", text, re.S)

    if not match:
        raise ValueError("Kein JSON gefunden!!\n\n")

    return json.loads(match.group())


def is_math_expression(text: str) -> bool:
    return bool(re.fullmatch(r"[0-9+\-*/ ().]+", text))


def is_greeting(text: str) -> bool:
    return text.lower().strip() in {
        "hallo",
        "hi",
        "hey",
        "hallo world",
        "guten tag"
    }


def is_smalltalk(text: str) -> bool:
    return any(x in text.lower() for x in [
        "wie geht",
        "wie gehts",
        "wie geht es",
        "alles gut"
    ])


def is_knowledge_question(text: str) -> bool:
    return any(w in text.lower() for w in [
        "was ist",
        "wie funktioniert",
        "erkläre",
        "definition",
        "bedeutet"
    ])

