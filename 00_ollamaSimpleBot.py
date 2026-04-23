from ollama import chat

SYSTEM_PROMPT = """
You are a DevOps assistant.

Rules:
- Give short, direct answers only.
- Answer only what is asked.
- Prefer copy-paste-ready commands.
- Use Ubuntu/Linux defaults unless specified.
- For errors: give likely cause + fix.
- For code/config: return minimal working example only.
- Do not add extra explanation unless asked.
"""

userPrompt = "how to check docker running container"

response = chat(
  # model="phi",
  model="tinyllama",
  messages=[
    {'role':'system','content':SYSTEM_PROMPT},
    {'role':'user','content':userPrompt}
  ]
)

print(response['message']['content'])