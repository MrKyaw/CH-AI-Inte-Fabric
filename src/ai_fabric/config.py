"""Environment configuration with redacted credentials and conservative bounds."""

import os
import re

from pydantic import BaseModel, ConfigDict, Field, SecretStr, model_validator


def identifier(value: str) -> str:
    if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]{0,62}", value):
        raise ValueError("identifier must contain only letters, digits, and underscores")
    return value


class FabricConfig(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    host: str = "127.0.0.1"
    port: int = Field(default=18123, ge=1, le=65535)
    username: str = "default"
    password: SecretStr = SecretStr("")
    database: str = "fabric"
    tenant_id: str = Field(default="demo", min_length=1, max_length=128)
    secure: bool = False
    connect_timeout: int = Field(default=5, ge=1, le=60)
    timeout: int = Field(default=15, ge=1, le=300)
    read_retries: int = Field(default=2, ge=0, le=5)
    batch_size: int = Field(default=1000, ge=1, le=100_000)
    max_query_threads: int = Field(default=2, ge=1, le=16)
    max_concurrency: int = Field(default=4, ge=1, le=64)
    queue_capacity: int = Field(default=16, ge=1, le=1024)
    dimensions: int = Field(default=384, ge=1, le=4096)
    model_version: str = "BAAI/bge-small-en-v1.5@aa8f8b060edb00e03bfdd08813a2949946c8ba55"

    @model_validator(mode="after")
    def validate_config(self) -> "FabricConfig":
        identifier(self.database)
        if self.host not in {"localhost", "127.0.0.1", "::1", "database"} and not self.secure:
            raise ValueError("remote connections require verified TLS")
        return self

    @classmethod
    def from_env(cls) -> "FabricConfig":
        mapping = {
            key: os.environ[f"FABRIC_{key.upper()}"]
            for key in cls.model_fields
            if f"FABRIC_{key.upper()}" in os.environ
        }
        return cls.model_validate(mapping)
