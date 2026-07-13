from services.gemini_service import ask_llm

response = ask_llm(
    "Give me 3 business ideas in one sentence."
)

print(response)