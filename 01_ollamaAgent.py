# ChatOllama = connects LangChain to a local Ollama model like phi, tinyllama
from langchain_ollama import ChatOllama
# create_agent = creates an agent that can decide when to call tools
from langchain.agents import create_agent

from tools.dockerTools import (
  get_all_containers,get_container_logs,get_running_containers,get_images
)
from tools.k8sTools import (
  get_pods
)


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


### Agent Code ###
user_prompt = input("Enter prompt: ")

# phi,tinyllama doesnt support this
model = ChatOllama(
    model="qwen2.5:3b",
    temperature=0.3,
    num_predict=200
)

tools = [
    get_running_containers,
    get_all_containers,
    get_container_logs,
    get_images,
    get_pods
]

agent = create_agent(
    model=model,
    tools=tools,
    system_prompt=SYSTEM_PROMPT
)

response = agent.invoke({
    "messages": [
        {
            "role": "user",
            "content": user_prompt
        }
    ]
})

print(response["messages"][-1].content)



    
