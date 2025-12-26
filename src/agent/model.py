
import os
from google import genai
from google.genai.errors import ClientError
from google.genai import types
from dotenv import load_dotenv


CACHE = {}

# client:
load_dotenv()
client1 = genai.Client(api_key=os.getenv("GEMINI_API_KEY1"))
client2 = genai.Client(api_key=os.getenv("GEMINI_API_KEY2"))
client3 = genai.Client(api_key=os.getenv("OPENAI_API_KEY1"))


def my_model(prompt: str, force_json: bool = False) -> str:
    if prompt in CACHE:
        return CACHE[prompt]

    if not prompt:
        raise ValueError("Kein Prompt!!\nDas darf nicht so sein!\n")

    print("Running: my_model")

    config = types.GenerateContentConfig(
        temperature=0,
    )

    if force_json:
        config.response_mime_type = "application/json"


    try:
        client = client1
        response = client.models.generate_content(
            model="gemini-2.5-flash-lite",
            contents=prompt,
            config=config,
        )

        CACHE[prompt] = response.text
        return response.text

    except ClientError as e:
        if "429" in str(e):
            print("API1-Limit ist leider erreicht.\n\n")
            pass

    try:
        client = client2
        response = client.models.generate_content(
            model="gemini-2.5-flash-lite",
            contents=prompt,
            config=config,
        )

        CACHE[prompt] = response.text
        return response.text

    except ClientError as e:
        if "429" in str(e):
            return "API2-Limit auch erreicht. Bitte kurz warten und erneut versuchen."
        raise
