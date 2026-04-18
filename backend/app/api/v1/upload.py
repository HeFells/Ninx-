from fastapi import APIRouter
from pydantic import BaseModel

from app.services.storage_service import StorageService

router = APIRouter()


class UploadRequest(BaseModel):
    key: str


@router.post('/presigned-url')
def create_upload_url(payload: UploadRequest):
    return {'url': StorageService().generate_presigned_upload(payload.key)}
