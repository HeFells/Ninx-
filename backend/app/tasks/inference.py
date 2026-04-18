from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

from app.services.inference_service import celery_app

MODEL_CACHE: dict[str, tuple[AutoTokenizer, AutoModelForCausalLM]] = {}


def get_model(model_slug: str):
    if model_slug not in MODEL_CACHE:
        tokenizer = AutoTokenizer.from_pretrained(model_slug)
        model = AutoModelForCausalLM.from_pretrained(model_slug, torch_dtype=torch.float16, device_map='auto')
        MODEL_CACHE[model_slug] = (tokenizer, model)
    return MODEL_CACHE[model_slug]


@celery_app.task(name='app.tasks.inference.run_completion')
def run_completion(model_slug: str, prompt: str, max_new_tokens: int = 256) -> dict[str, str]:
    tokenizer, model = get_model(model_slug)
    encoded = tokenizer(prompt, return_tensors='pt').to(model.device)
    output = model.generate(**encoded, max_new_tokens=max_new_tokens)
    text = tokenizer.decode(output[0], skip_special_tokens=True)
    return {'text': text}
