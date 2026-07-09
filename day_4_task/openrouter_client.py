from openai import OpenAI
from config import *


def get_system_prompt(choice):
    return SYSTEM_PROMPTS.get(choice)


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

print("=" * 60)
print("      Merge and Conflict Resolution in OPENROUTER Project")
print("=" * 60)

print("""
Select Prompt Type

1. Persona Prompt
2. JSON Prompt
3. Few-shot Prompt
""")

choice = input("Enter your choice (1-3): ")

system_prompt = get_system_prompt(choice)

if system_prompt is None:
    print("Invalid Choice!")
    exit()

print("\nType 'exit' anytime to quit.\n")

while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    try:
        answer = call_openrouter(system_prompt, user_input)
        print("\nAssistant:")
        print(answer)
        print()

    except Exception as e:
        print("\nSomething went wrong!")
        print(e)