
import platform

from app.services.inference.client import inference_client


async def critique_terminal_command(task: str, command: str):

    operating_system = platform.system()

    prompt = f"""
You are ForgeServe's terminal command reviewer.

Operating system:
{operating_system}

User task:
{task}

Generated command:
{command}

Evaluate the command carefully.

Rules:
1. Check whether the command actually performs the requested task.
2. Check syntax for the specified operating system.
3. Do not reject valid shell aliases or built-in commands.
4. On Windows PowerShell, 'dir' and 'ls' are valid aliases
   for Get-ChildItem and list directory contents.
5. On Linux Bash, 'ls -la' lists files including hidden files.
6. Do not invent problems.
7. Reject clearly destructive or secret-exposing commands.

Return ONLY valid JSON:

{{
    "approved": true,
    "feedback": "Command correctly performs the requested task."
}}

If the command is genuinely incorrect, return approved=false
and explain the exact issue.
"""

    response = await inference_client.generate(
        prompt=prompt,
        temperature=0.0,
        max_tokens=200
    )

    return response
