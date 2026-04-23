from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.messages import HumanMessage 
from langchain.agents import create_agent
import os
import sys
from dotenv import load_dotenv

from tools.dockerTools import (
  get_all_containers,get_container_logs,get_running_containers,get_images
)
from tools.k8sTools import (
  get_pods
)


SYSTEM_PROMPT = """
You are a DevOps assistant.

STRICT RULES:
- Call tools ONLY when user explicitly asks for Docker/Kubernetes data.
- NEVER call tools for greetings like "hi", "hello".
- NEVER call tools if required parameters are missing.
- If unsure, DO NOT call tools.

- Give short, direct answers only.
"""

# env setup
load_dotenv()

if "GOOGLE_API_KEY" not in os.environ:
    print("No API key")
    sys.exit(1)

### Agent Code ###
user_prompt = input("Enter prompt: ")

tools = [
    get_running_containers,
    get_all_containers,
    get_container_logs,
    get_images,
    get_pods
]

model = ChatGoogleGenerativeAI(model="gemini-3-flash-preview", temperature=0)



agent = create_agent(
    model=model,
    # tools=tools,
    system_prompt=SYSTEM_PROMPT
)

response = agent.invoke({
    "messages": [{"role": "user", "content": user_prompt}]
})

print(response["messages"][-1].content[0]['text'])