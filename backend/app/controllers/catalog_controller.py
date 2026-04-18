from sqlalchemy.orm import Session

from app.repositories.artifact_repository import ArtifactRepository
from app.services.model_service import DatasetService, ModelService


class CatalogController:
    def __init__(self, db: Session):
        repository = ArtifactRepository(db)
        self.model_service = ModelService(repository)
        self.dataset_service = DatasetService(repository)

    def list_models(self):
        return self.model_service.list_models()

    def list_datasets(self):
        return self.dataset_service.list_datasets()
