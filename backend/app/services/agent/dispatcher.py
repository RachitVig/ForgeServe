
import asyncio
import inspect

from app.services.agent.registry import agent_registry


async def dispatch_task(task: dict):

    agent_name = task["agent"]
    description = task["description"]

    handler = agent_registry.get(agent_name)

    if inspect.iscoroutinefunction(handler):
        result = await handler(description)
    else:
        result = await asyncio.to_thread(
            handler,
            description
        )

    return {
        "task_id": task["task_id"],
        "agent": agent_name,
        "result": result
    }
