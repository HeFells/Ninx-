from fastapi import APIRouter

from app.controllers.inference_controller import CompletionRequest, InferenceController

router = APIRouter()


@router.post('/completions')
def create_completion(payload: CompletionRequest):
    return InferenceController().create_completion(payload)
