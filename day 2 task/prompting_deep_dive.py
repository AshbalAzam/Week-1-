import os
import sys
from dotenv import load_dotenv

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL", "gpt-4o-mini")
OPENROUTER_BASE_URL = os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")


def call_openrouter(system_prompt, user_input):
    try:
        from openai import OpenAI
    except Exception:
        print("Missing dependency ")
        sys.exit(1)

    client = OpenAI(api_key=OPENROUTER_API_KEY, base_url=OPENROUTER_BASE_URL)
    response = client.chat.completions.create(
        model=OPENROUTER_MODEL,
        temperature=1,
        messages=[{"role": "system", "content": system_prompt}, {"role": "user", "content": user_input}],
    )
    try:
        return response.choices[0].message.content
    except Exception:
        return response["choices"][0]["message"]["content"]


def detailed_prompt():
    return (
        "You are an experienced Python instructor.\n\n"
        "Rules:\n"
        "1. Use simple English.\n"
        "2. Keep answer below 150 words.\n"
        "3. Give one analogy.\n"
        "4. Give one code example.\n"
    )


def main():
    if not OPENROUTER_API_KEY:
        print("Missing OPENROUTER_API_KEY environment variable. Put it in a .env file or set it in your environment.")
        sys.exit(1)

    # Read a simple question from the user
    print("i'm a Python instructor. Ask me a question about Python programming.")
    user_input = input("Enter your question: ")
    if not user_input:
        print("No question provided")
        sys.exit(1)

    system_prompt = "You are a helpful assistant."
    print(call_openrouter(system_prompt, user_input))


if __name__ == "__main__":
    main()