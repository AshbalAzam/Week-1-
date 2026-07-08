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
You are a product classifier.

Return ONLY valid JSON.

Examples

Input:
Apple iPhone 16

Output:
{
    "category":"Smartphone",
    "brand":"Apple"
}

Input:
Dell XPS 15

Output:
{
    "category":"Laptop",
    "brand":"Dell"
}
"""
print("Enter a product name to classify:")
user_input = input()

response = call_openrouter(system_prompt, user_input)

print(response)

data = json.loads(response)

print("\nParsed Result")

print("Category :", data["category"])
print("Brand    :", data["brand"])