
import httpx

from app.core.config import settings


class InferenceClient:
    def __init__(self):
        self.base_url = settings.INFERENCE_BASE_URL.rstrip("/")
        self.api_key = settings.INFERENCE_API_KEY
        self.model = settings.INFERENCE_MODEL

    async def generate(
        self,
        prompt: str,
        temperature: float = 0.2,
        max_tokens: int = 256
    ):
        url = f"{self.base_url}/v1/chat/completions"

        headers = {}

        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"

        payload = {
            "model": self.model,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "temperature": temperature,
            "max_tokens": max_tokens
        }

        async with httpx.AsyncClient(timeout=120.0) as client:
            response = await client.post(
                url,
                json=payload,
                headers=headers
            )

            response.raise_for_status()

            result = response.json()

        return result["choices"][0]["message"]["content"]


inference_client = InferenceClient()
