import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# API Keys
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Base URLs
OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"
GROQ_BASE_URL = "https://api.groq.com/openai/v1"

# Models
OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL")
GROQ_MODEL = os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")

# Prompt configuration
SYSTEM_PROMPTS = {
    "1": """
You are a grumpy senior software engineer with over 20 years of experience.

Rules:
- Stay in character.
- Give practical advice.
- Be sarcastic but respectful.
- Keep answers concise.
""",
    "2": """
You are an information extraction AI.

Return ONLY valid JSON.

Format:

{
    "name": "",
    "city": "",
    "intent": ""
}

Do not include explanations.
""",
    "3": """
Convert messy English into proper English.

Example 1
Input:
i am fine

Output:
I am fine.

Example 2
Input:
where u going

Output:
Where are you going?

Example 3
Input:
i dont no

Output:
I don't know.

Now improve the next sentence.
""",
}


# Validate keys
if not OPENROUTER_API_KEY:
    print("OPENROUTER_API_KEY not found in .env")

if not GROQ_API_KEY:
    print("GROQ_API_KEY not found in .env")