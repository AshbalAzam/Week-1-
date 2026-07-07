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
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_input}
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
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_input}
        ]
    )
    return response.choices[0].message.content


def is_rate_limit_error(error):
    message = str(error).lower()
    return any(keyword in message for keyword in ["429", "rate", "retry_after", "temporarily rate-limited"])


print("=" * 50)
print("      OPENROUTER PROMPTING PROJECT")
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
        if is_rate_limit_error(e):
            print("\nOpenRouter is rate-limited. Switching to Groq...\n")
            try:
                answer = call_groq(system_prompt, user_input)
                print("\nAssistant (via Groq):")
                print(answer)
                print()
            except Exception as groq_error:
                print("\nBoth providers failed.")
                print(groq_error)
        else:
            print("\nSomething went wrong!")
            print(e)