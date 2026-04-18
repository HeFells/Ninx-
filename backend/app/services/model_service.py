from app.repositories.artifact_repository import ArtifactRepository


class ModelService:
    def __init__(self, artifact_repository: ArtifactRepository):
        self.artifact_repository = artifact_repository

    def list_models(self):
        return self.artifact_repository.list_models()


class DatasetService:
    def __init__(self, artifact_repository: ArtifactRepository):
        self.artifact_repository = artifact_repository

    def list_datasets(self):
        return self.artifact_repository.list_datasets()
