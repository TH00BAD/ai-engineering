from anthropic import Anthropic

client = Anthropic()

conversation_history = []

def chat(user_message):

    conversation_history.append({
        "role": "user",
        "content": user_message
    })

    response = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=1024,
        system="You are a helpful AI assistant. Be concise and direct.",
        messages=conversation_history
    )

    assistant_message = response.content[0].text
    conversation_history.append({
        "role": "assistant",
        "content": assistant_message
    })

    return assistant_message

print("=== Claude Chatbot ===\n")

response1 = chat("What is machine learning in one sentence?")
print(f"Q: What is machine learning in one sentence?\nA: {response1}\n")

response2 = chat("Can you give me a real-world example?")
print(f"Q: Can you give me a real-world example?\nA: {response2}\n")

response3 = chat("How is that different from deep learning?")
print(f"Q: How is that different from deep learning?\nA: {response3}\n")

print("=== Conversation History ===")
for msg in conversation_history:
    print(f"{msg['role'].upper()}: {msg['content'][:100]}...")
