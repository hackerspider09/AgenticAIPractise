from ollama import chat

stream = chat(
    model="phi",
    messages=[{"role": "user", "content": "how to check docker running container"}],
    stream=True
)

for chunk in stream:
    print(chunk["message"]["content"], end="", flush=True)