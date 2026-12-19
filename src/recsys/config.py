"""One place that loads every setting."""

from functools import lru_cache
from pathlib import Path

import yaml
from pydantic_settings import BaseSettings, SettingsConfigDict

ROOT = Path(__file__).resolve().parents[2]


class Env(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=ROOT / ".env", extra="ignore"
    )

    aws_access_key_id: str = "recsys_access_key"
    aws_secret_access_key: str = "recsys_secret_key"
    aws_default_region: str = "us-east-1"
    s3_endpoint_url: str = "http://localhost:8333"
    kafka_bootstrap_servers: str = "localhost:9092"
    redis_url: str = "redis://localhost:6379/0"
    mlflow_tracking_uri: str = "http://localhost:5001"


@lru_cache
def env() -> Env:
    return Env()


@lru_cache
def settings() -> dict:
    path = ROOT / "config" / "settings.yaml"
    return yaml.safe_load(path.read_text(encoding="utf-8"))
