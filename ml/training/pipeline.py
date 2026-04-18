"""Training orchestration script stub."""

from pathlib import Path


def launch_finetuning(config_path: str) -> str:
    config = Path(config_path)
    return f"Finetuning job submitted with config: {config.resolve()}"
