
from pydantic import BaseModel, Field


class AgentPlanRequest(BaseModel):
    request: str = Field(min_length=1, max_length=5000)
    groq_api_key: str = Field(min_length=1)
    model: str = "openai/gpt-oss-120b"


class TerminalPrepareRequest(BaseModel):
    task: str = Field(min_length=1, max_length=2000)
    groq_api_key: str = Field(min_length=1)
    model: str = "openai/gpt-oss-120b"


class TerminalApprovalRequest(BaseModel):
    approval_id: str = Field(min_length=1)
