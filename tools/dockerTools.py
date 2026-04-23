# @tool = converts normal Python functions into tools the agent can use
from langchain_core.tools import tool
import subprocess

### Tools ###
@tool
def get_running_containers():
    """List currently running Docker containers."""
    result = subprocess.run(
        ["docker", "ps"],
        capture_output=True,
        text=True
    )
    return result.stdout or result.stderr


@tool
def get_all_containers():
    """List all Docker containers, including stopped ones."""
    result = subprocess.run(
        ["docker", "ps", "-a"],
        capture_output=True,
        text=True
    )
    return result.stdout or result.stderr


@tool
def get_container_logs(container_name):
    """Get logs for a Docker container by name."""
    result = subprocess.run(
        ["docker", "logs", container_name],
        capture_output=True,
        text=True
    )
    return result.stdout or result.stderr

@tool
def get_images():
    """List all Docker images available on the system."""
    result = subprocess.run(
        ["docker", "images"],
        capture_output=True,
        text=True
    )
    return result.stdout or result.stderr