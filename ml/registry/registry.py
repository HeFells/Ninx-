"""Model registry metadata layer."""

from dataclasses import dataclass


@dataclass
class ModelVersion:
    model_id: str
    version: str
    storage_key: str
    metrics: dict[str, float]
