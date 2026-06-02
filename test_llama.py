import ollama

response = ollama.chat(
    model="llama3",
    messages=[
        {
            "role": "user",
            "content": "What is a hotel?"
        }
    ]
)

print(response["message"]["content"])