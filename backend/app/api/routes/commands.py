
from fastapi import APIRouter, HTTPException

from app.schemas.command import GenerateRequest, GenerateResponse
from app.services.inference.client import inference_client

router = APIRouter()


@router.post("/generate", response_model=GenerateResponse)
async def generate_command(request: GenerateRequest):

    try:
        result = await inference_client.generate(
            prompt=request.prompt,
            temperature=request.temperature,
            max_tokens=request.max_tokens
        )

        return GenerateResponse(
            response=result,
            model=inference_client.model
        )

    except Exception as error:
        raise HTTPException(
            status_code=502,
            detail=f"Model inference failed: {str(error)}"
        )
