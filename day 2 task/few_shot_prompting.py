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
Classify sentiment.

Example 1

Input:
I love this phone.

Output:
Positive

Example 2

Input:
This movie is terrible.

Output:
Negative

Example 3

Input:
The product is okay.

Output:
Neutral

Only output one word.
"""

user_input = input("Enter a sentence: ")

answer = call_openrouter(system_prompt, user_input)

print(answer)