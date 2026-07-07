from openai import OpenAI
from config import *
from prompts import *

client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url=GROQ_BASE_URL
)


def get_system_prompt(choice):
    if choice == "1":
        return PERSONA_PROMPT
    elif choice == "2":
        return JSON_PROMPT
    elif choice == "3":
        return FEWSHOT_PROMPT
    else:
        return None


print("=" * 50)
print("         GROQ PROMPTING PROJECT")
print("=" * 50)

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

print("\nType 'exit' anytime to quit.\n")

while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    try:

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

        print("\nAssistant:")
        print(response.choices[0].message.content)
        print()

    except Exception as e:

        print("\nSomething went wrong!")
        print(e)
        