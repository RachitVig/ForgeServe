
from app.services.inference.client import inference_client


async def generate_terminal_command(
    task: str,
    feedback: str = ""
):

    prompt = f"""
You are ForgeServe's specialized Linux terminal command agent.

Your task is to generate a correct command
for the user's requested task.

Execution Environment:
- Operating System: Linux
- Shell: Bash
- Working Directory: /workspace
- Execution: Isolated Docker container

User task:
{task}

Previous command feedback:
{feedback if feedback else "No previous feedback. Generate the initial command."}

Rules:
- Generate commands strictly for Linux Bash.
- Never generate Windows CMD or PowerShell commands.
- Return only the terminal command.
- Do not include Markdown.
- Do not explain the command.
- Prefer safe, non-destructive commands.
- Never generate commands that expose secrets.
- Do not use sudo.
- Do not assume internet access.
- Do not access files outside /workspace.
- If the task is ambiguous or potentially destructive,
  ask for clarification instead of guessing.
- Correct the issues mentioned in previous feedback.
- Understand every requirement in the user's task.
- The generated command must satisfy ALL requested requirements.
- Do not perform only a subset of the requested task.
- When asked to list all files including hidden files,
  use: ls -la
- When asked to list files recursively, use an appropriate
  recursive command such as find.
- Before returning, mentally verify that the command
  actually produces the requested result.
"""

    command = await inference_client.generate(
        prompt=prompt,
        temperature=0.1,
        max_tokens=256
    )

    return {
        "command": command.strip(),
        "model": inference_client.model
    }
