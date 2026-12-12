
from fastapi import APIRouter, HTTPException
import asyncio
from app.schemas.command import (
    ProjectAskRequest,
    ProjectAskResponse
)
from app.schemas.command import (
    ProjectIngestRequest,
    ProjectIngestResponse
)

from app.services.retrieval.ingestion import ingest_project

from app.services.retrieval.rag_service import ask_project


router = APIRouter()


@router.post(
    "/ask",
    response_model=ProjectAskResponse
)
async def ask_about_project(request: ProjectAskRequest):

    try:
        result = await ask_project(request.question,request.project_path)

        return ProjectAskResponse(
            answer=result["answer"],
            sources=result["sources"]
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Project RAG failed: {str(error)}"
        )
@router.post("/ingest", response_model=ProjectIngestResponse)
async def ingest_project_files(request: ProjectIngestRequest):
    try:
        indexed_chunks = await asyncio.to_thread(
            ingest_project,
            request.project_path
        )

        return ProjectIngestResponse(
            indexed_chunks=indexed_chunks
        )

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Project ingestion failed: {str(error)}"
        )
