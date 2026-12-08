
from fastapi import APIRouter, HTTPException

from app.schemas.agent import AgentPlanRequest
from app.services.agent.orchestrator import Orchestrator
from app.services.agent.dispatcher import dispatch_task
from app.schemas.agent import (
    TerminalPrepareRequest,
    TerminalApprovalRequest
)

from app.services.agent.terminal_workflow import (
    prepare_terminal_task,
    approve_terminal_task
)

router = APIRouter()


@router.post("/plan")
async def create_agent_plan(request: AgentPlanRequest):

    try:
        orchestrator = Orchestrator(
            api_key=request.groq_api_key,
            model=request.model
        )

        result = await orchestrator.plan(
            user_request=request.request
        )

        return result

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=502,
            detail="Orchestrator request failed"
        )


@router.post("/run")
async def run_agent(request: AgentPlanRequest):

    try:
        orchestrator = Orchestrator(
            api_key=request.groq_api_key,
            model=request.model
        )

        plan_result = await orchestrator.plan(
            user_request=request.request
        )

        plan = plan_result["plan"]

        task_results = []

        for task in plan["tasks"]:

            result = await dispatch_task(task)

            task_results.append(result)

        return {
            "objective": plan["objective"],
            "plan": plan,
            "task_results": task_results
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=502,
            detail="Agent execution failed"
        )


@router.post("/terminal/prepare")
async def prepare_terminal(request: TerminalPrepareRequest):

    try:
        return await prepare_terminal_task(
            task=request.task,
            groq_api_key=request.groq_api_key,
            model=request.model
        )

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:
        print("TERMINAL ERROR:", repr(error))
        raise HTTPException(
        status_code=502,
        detail="Terminal command preparation failed"
    )


@router.post("/terminal/approve")
async def approve_terminal(request: TerminalApprovalRequest):

    try:
        return await approve_terminal_task(request.approval_id)

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Terminal execution failed"
        )
