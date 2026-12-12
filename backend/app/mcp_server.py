
import os
import httpx

from mcp.server.mcpserver import MCPServer


mcp = MCPServer("ForgeServe")

BACKEND_URL = os.getenv(
    "FORGESERVE_BACKEND_URL",
    "http://localhost:8000"
).rstrip("/")

GROQ_MODEL = os.getenv(
    "FORGESERVE_GROQ_MODEL",
    "openai/gpt-oss-120b"
)


@mcp.tool()
async def generate_and_critique_command(task: str) -> dict:
    """
    Generate a Linux terminal command using ForgeServe's Qwen model
    and critique it using the developer's own Groq API key.

    This tool does not execute commands.
    """

    api_key = os.getenv("FORGESERVE_GROQ_API_KEY")

    if not api_key:
        return {
            "status": "error",
            "message": "FORGESERVE_GROQ_API_KEY is not configured."
        }

    if not task.strip():
        return {
            "status": "error",
            "message": "Task cannot be empty."
        }

    payload = {
        "task": task,
        "groq_api_key": api_key,
        "model": GROQ_MODEL
    }

    try:
        async with httpx.AsyncClient(timeout=120.0) as client:

            response = await client.post(
                f"{BACKEND_URL}/api/v1/agent/terminal/prepare",
                json=payload
            )

            response.raise_for_status()

            return response.json()

    except httpx.HTTPStatusError as error:
        return {
            "status": "error",
            "message": "ForgeServe backend rejected the request.",
            "http_status": error.response.status_code
        }

    except httpx.RequestError:
        return {
            "status": "error",
            "message": "Could not connect to ForgeServe backend."
        }


if __name__ == "__main__":
    mcp.run(transport="stdio")
