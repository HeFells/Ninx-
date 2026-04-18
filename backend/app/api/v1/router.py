from fastapi import APIRouter

from app.api.v1 import auth, datasets, inference, models, upload

api_router = APIRouter()
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(models.router, prefix="/models", tags=["models"])
api_router.include_router(datasets.router, prefix="/datasets", tags=["datasets"])
api_router.include_router(inference.router, prefix="/inference", tags=["inference"])
api_router.include_router(upload.router, prefix="/upload", tags=["upload"])
