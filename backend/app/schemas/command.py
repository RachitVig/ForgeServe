
from pydantic import BaseModel, Field


class GenerateRequest(BaseModel):
    prompt: str = Field(
        min_length=1,
        max_length=10000
    )

    temperature: float = Field(
        default=0.2,
        ge=0.0,
        le=2.0
    )

    max_tokens: int = Field(
        default=256,
        ge=1,
        le=1024
    )


class GenerateResponse(BaseModel):
    response: str
    model: str


# RAG request
class ProjectAskRequest(BaseModel):
    question: str = Field(
        min_length=1,
        max_length=10000
    )

    project_path: str = Field(
        min_length=1,
        max_length=1000
    )

# RAG response
class ProjectAskResponse(BaseModel):
    answer: str
    sources: list[str]

class ProjectIngestRequest(BaseModel):
    project_path: str = Field(
        min_length=1,
        max_length=1000
    )


class ProjectIngestResponse(BaseModel):
    indexed_chunks: int
