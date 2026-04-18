from pydantic import BaseModel

from app.services.inference_service import InferenceService


class CompletionRequest(BaseModel):
    model_slug: str
    prompt: str
    max_new_tokens: int = 256


class InferenceController:
    def __init__(self):
        self.service = InferenceService()

    def create_completion(self, payload: CompletionRequest) -> dict[str, str]:
        task_id = self.service.enqueue_completion(
            model_slug=payload.model_slug,
            prompt=payload.prompt,
            max_new_tokens=payload.max_new_tokens,
        )
        return {"task_id": task_id, "status": "queued"}
