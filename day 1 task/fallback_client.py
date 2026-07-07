from openai import OpenAI
from config import *
from prompts import *


def get_system_prompt(choice):
    if choice == "1":
        return PERSONA_PROMPT
    elif choice == "2":
        return JSON_PROMPT
    elif choice == "3":
        return FEWSHOT_PROMPT
    else:
        return None


def call_openrouter(system_prompt, user_input):

    client = OpenAI(
        api_key=OPENROUTER_API_KEY,
        base_url=OPENROUTER_BASE_URL
    )

    response = client.chat.completions.create(
        model=OPENROUTER_MODEL,
        temperature=0,
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": user_input
            }
        ]
    )

    return response.choices[0].message.content


def call_groq(system_prompt, user_input):

    client = OpenAI(
        api_key=GROQ_API_KEY,
        base_url=GROQ_BASE_URL
    )

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        temperature=0,
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": user_input
            }
        ]
    )

    return response.choices[0].message.content


print("=" * 55)
print("        AI PROMPTING PROJECT (AUTO FALLBACK)")
print("=" * 55)

print("""
Select Prompt Type

1. Persona Prompt
2. JSON Prompt
3. Few-shot Prompt
""")

choice = input("Enter your choice (1-3): ")

system_prompt = get_system_prompt(choice)

if system_prompt is None:
    print("Invalid choice!")
    exit()

print("\nType 'exit' to quit.\n")

while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    # Try OpenRouter
    try:

        answer = call_openrouter(system_prompt, user_input)

        print("\nProvider : OpenRouter")
        print("--------------------------------")
        print(answer)
        print()

    except Exception as openrouter_error:

        print("\nOpenRouter failed.")
        print(openrouter_error)
        print("\nSwitching to Groq...\n")

        # Try Groq
        try:

            answer = call_groq(system_prompt, user_input)

            print("Provider : Groq")
            print("--------------------------------")
            print(answer)
            print()

        except Exception as groq_error:

            print("\nBoth providers failed!")
            print(groq_error)