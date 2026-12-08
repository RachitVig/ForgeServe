
import logging
from uuid import uuid4

from app.services.agent.terminal_agent import generate_terminal_command
from app.services.agent.orchestrator import Orchestrator


logger = logging.getLogger(__name__)

# Temporary in-memory approval store
pending_commands = {}

# Execution will remain disabled until Linux sandbox is ready.
EXECUTION_ENABLED = False


def validate_critique(critique: dict):

    if not isinstance(critique, dict):
        raise ValueError("Invalid critic response")

    if not isinstance(critique.get("approved"), bool):
        raise ValueError("Invalid approval value")

    if not isinstance(critique.get("feedback"), str):
        raise ValueError("Invalid feedback")

    return critique


async def prepare_terminal_task(
    task: str,
    groq_api_key: str,
    model: str
):

    if not task or not task.strip():
        raise ValueError("Task cannot be empty")

    orchestrator = Orchestrator(
        api_key=groq_api_key,
        model=model
    )

    attempts = []
    revised = False

    # STEP 1: Initial Qwen generation
    logger.info("STEP 1: Initial Qwen generation started")

    generated = await generate_terminal_command(task)

    if not isinstance(generated, dict):
        raise ValueError("Invalid Qwen response")

    command = generated.get("command", "").strip()
    generated_model = generated.get("model", "unknown")

    if not command:
        raise ValueError("Qwen generated an empty command")

    initial_command = command

    logger.info("Initial command generated: %s", command)

    # STEP 2: First GPT-OSS critique
    logger.info("STEP 2: First GPT-OSS critique started")

    critique = await orchestrator.critique_command(
        task=task,
        command=command
    )

    critique = validate_critique(critique)

    attempts.append({
        "attempt": 1,
        "command": command,
        "critique": critique
    })

    logger.info(
        "First critique approved: %s",
        critique["approved"]
    )

    # STEP 3: One revision maximum
    if not critique["approved"]:

        logger.info("STEP 3: Qwen revision started")

        revised_result = await generate_terminal_command(
            task=task,
            feedback=critique["feedback"]
        )

        if not isinstance(revised_result, dict):
            raise ValueError("Invalid Qwen revision response")

        command = revised_result.get("command", "").strip()

        if not command:
            raise ValueError("Qwen generated an empty revised command")

        revised = True

        logger.info("Revised command generated: %s", command)

        # STEP 4: Second GPT-OSS critique
        logger.info("STEP 4: Second GPT-OSS critique started")

        critique = await orchestrator.critique_command(
            task=task,
            command=command
        )

        critique = validate_critique(critique)

        attempts.append({
            "attempt": 2,
            "command": command,
            "critique": critique
        })

        logger.info(
            "Second critique approved: %s",
            critique["approved"]
        )

    # STEP 5: Block rejected commands
    if not critique["approved"]:

        logger.warning(
            "Terminal workflow: Final command rejected"
        )

        return {
            "status": "rejected",
            "initial_command": initial_command,
            "command": command,
            "model": generated_model,
            "critique": critique,
            "attempts": attempts,
            "revised": revised
        }

    # STEP 6: Create human approval request
    approval_id = str(uuid4())

    pending_commands[approval_id] = {
        "task": task,
        "command": command,
        "model": generated_model,
        "critique": critique,
        "attempts": attempts,
        "revised": revised
    }

    logger.info(
        "Terminal workflow: Approval request created"
    )

    return {
        "status": "approval_required",
        "approval_id": approval_id,
        "initial_command": initial_command,
        "command": command,
        "model": generated_model,
        "critique": critique,
        "attempts": attempts,
        "revised": revised
    }


async def approve_terminal_task(approval_id: str):

    pending = pending_commands.get(approval_id)

    if pending is None:
        raise ValueError("Invalid or expired approval request")

    if not pending["critique"]["approved"]:
        raise ValueError("Command failed critique. Execution blocked.")

    # Execution must wait for the isolated sandbox.
    if not EXECUTION_ENABLED:
        raise ValueError(
            "Execution is disabled. Linux sandbox is not ready."
        )

    # Approval is consumed only when execution is enabled.
    pending_commands.pop(approval_id)

    logger.info("Terminal workflow: Execution requested")

    # Sandbox executor will be integrated here.
    raise NotImplementedError(
        "Sandbox executor has not been integrated yet."
    )
