from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.artifact import DatasetArtifact, ModelArtifact


class ArtifactRepository:
    def __init__(self, db: Session):
        self.db = db

    def list_models(self) -> list[ModelArtifact]:
        return list(self.db.execute(select(ModelArtifact)).scalars().all())

    def list_datasets(self) -> list[DatasetArtifact]:
        return list(self.db.execute(select(DatasetArtifact)).scalars().all())
