
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.tools.terminal import execute_command

router = APIRouter()


class TerminalRequest(BaseModel):
    command: str = Field(min_length=1, max_length=2000)


@router.post("/execute")
async def run_terminal(request: TerminalRequest):

    try:
        result = await execute_command(request.command)
        return result

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
