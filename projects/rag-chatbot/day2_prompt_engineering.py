import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import errors, types

MODELS = ("gemini-3.8-flash", "gemini-flash-lite-latest")

def generate_with_fallback(client, contents, config=None):
    for index, model in enumerate(MODELS):
        try:
            return client.models.generate_content(
                model=model,
                contents=contents,
                config=config,
            )
        except errors.ServerError as exc:
            if exc.code != 503 or index == len(MODELS) - 1:
                raise

load_dotenv(Path(__file__).with_name(".env"))
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise RuntimeError("GEMINI_API_KEY is missing. Add it to .env file in this directory.")

client = genai.Client(api_key=api_key)

question = "Explain what a vector database is."

plain = generate_with_fallback(client, question)

strict = generate_with_fallback(
    client,
    question,
    config=types.GenerateContentConfig(
        system_instruction=(
            "You are a technical tutor. Answer in exactly 3 bullet points. "
            "Each bullet must be under 20 words. Use plain English, no jargon without explanation."
        ),
        max_output_tokens=300,
    ),
)

print("=== Without instruction ===")
print(plain.text)
print("\n=== With instruction ===")
print(strict.text)
