
import asyncio

from app.services.agent.dispatcher import dispatch_task


async def main():

    task = {
        "task_id": "task_1",
        "agent": "project_rag",
        "description": "How does the FastAPI application start?",
        "depends_on": []
    }
    task = {
    "task_id": "task_2",
    "agent": "terminal",
    "description": "Show all files and folders in the current directory",
    "depends_on": []
}

    result = await dispatch_task(task)

    print(result)


if __name__ == "__main__":
    asyncio.run(main())
