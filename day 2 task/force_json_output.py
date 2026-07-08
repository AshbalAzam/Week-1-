import json
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL")
OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"


def call_openrouter(system_prompt, user_input):

    client = OpenAI(
        api_key=OPENROUTER_API_KEY,
        base_url=OPENROUTER_BASE_URL
    )

    response = client.chat.completions.create(
        model=OPENROUTER_MODEL,
        temperature=0,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_input}
        ]
    )

    return response.choices[0].message.content


system_prompt = """
You are an information extraction AI.

Return ONLY valid JSON.

Format:

{
    "name": "",
    "city": "",
    "intent": ""
}

Do not include explanations.
"""

user_input = input("Enter your introduction: ")
response = call_openrouter(system_prompt, user_input)

print(response)

data = json.loads(response)

print("\nParsed JSON")

print(data["name"])
print(data["city"])
print(data["intent"])