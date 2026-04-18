"""Inference runner abstraction for local and remote execution."""

from dataclasses import dataclass


@dataclass
class InferenceRequest:
    model: str
    prompt: str
    max_new_tokens: int = 256


class LocalRunner:
    def run(self, request: InferenceRequest) -> dict[str, str]:
        # placeholder for vLLM/TGI integration
        return {"model": request.model, "completion": f"[stub] {request.prompt}"}
