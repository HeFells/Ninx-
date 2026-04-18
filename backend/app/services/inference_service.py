from celery import Celery

from app.core.config import settings

celery_app = Celery("ninx-worker", broker=settings.REDIS_URL, backend=settings.REDIS_URL)


class InferenceService:
    def enqueue_completion(self, model_slug: str, prompt: str, max_new_tokens: int = 256) -> str:
        task = celery_app.send_task(
            "app.tasks.inference.run_completion",
            kwargs={"model_slug": model_slug, "prompt": prompt, "max_new_tokens": max_new_tokens},
        )
        return task.id
