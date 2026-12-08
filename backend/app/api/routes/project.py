
from fastapi import APIRouter, HTTPException

from app.schemas.command import (
    ProjectAskRequest,
    ProjectAskResponse
)

from app.services.retrieval.rag_service import ask_project


router = APIRouter()


@router.post(
    "/ask",
    response_model=ProjectAskResponse
)
async def ask_about_project(request: ProjectAskRequest):

    try:
        result = await ask_project(request.question)

        return ProjectAskResponse(
            answer=result["answer"],
            sources=result["sources"]
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Project RAG failed: {str(error)}"
        )
