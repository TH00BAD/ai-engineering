import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv(Path(__file__).with_name(".env"))
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise RuntimeError("GEMINI_API_KEY is missing. Add it to projects/rag-chatbot/.env.")

client = genai.Client(api_key=api_key)
chat_session = client.chats.create(
    model="gemini-flash-lite-latest",
    config=types.GenerateContentConfig(max_output_tokens=1024),
)

conversation_history = []

def chat(user_message):

    response = chat_session.send_message(user_message)
    assistant_message = response.text or ""
    conversation_history.append({
        "role": "user",
        "parts": [user_message]
    })
    conversation_history.append({
        "role": "model",
        "parts": [assistant_message]
    })

    return assistant_message

print("=== Gemini Chatbot ===\n")

response1 = chat("What is machine learning in one sentence?")
print(f"Q: What is machine learning in one sentence?\nA: {response1}\n")

response2 = chat("Can you give me a real-world example?")
print(f"Q: Can you give me a real-world example?\nA: {response2}\n")

response3 = chat("How is that different from deep learning?")
print(f"Q: How is that different from deep learning?\nA: {response3}\n")

print("=== Conversation History ===")
for msg in conversation_history:
    print(f"{msg['role'].upper()}: {msg['parts'][0][:100]}...")
