
from fastapi import FastAPI
from app.api.routes.project import router as project_router
from app.api.routes.commands import router as commands_router
from app.api.routes.terminal import router as terminal_router
from app.api.routes.agent import router as agent_router

app = FastAPI(
    title="ForgeServe API",
    description="AI-powered Linux Command Assistant",
    version="1.0.0"
)

# Register API routes
app.include_router(
    commands_router,
    prefix="/api/v1",
    tags=["Commands"]
)
app.include_router(
    project_router,
    prefix="/api/v1/project",
    tags=["Project RAG"]
)
app.include_router(
    terminal_router,
    prefix="/api/v1/terminal",
    tags=["Terminal"]
)
app.include_router(
    agent_router,
    prefix="/api/v1/agent",
    tags=["AI Agent"]
)


@app.get("/")
async def root():
    return {
        "message": "ForgeServe API is running",
        "status": "online"
    }


@app.get("/health")
async def health():
    return {
        "status": "healthy"
    }
