from langchain_core.tools import tool
import subprocess

@tool
def get_pods(namespace = 'default'):
  '''
    List all pods in kubernetes namespace with there status
  '''

  result = subprocess.run(
    ["kubectl","get","pods","-n",namespace], capture_output=True,text=True
  )

  return result.stdout or result.stderr