# `src/ai_fabric/config.py`

Generated; edit the source or generator, then regenerate.

Purpose: validated runtime configuration and safe defaults.

SHA-256: `4b91b180a5ee5220ad9deabf279064dcbf223fbc62fa0e508354bc8d90e0e71f` · 48 source lines.

[Source](../../../../src/ai_fabric/config.py) · [Walkthrough index](../../index.md)

### Line 1

```text
"""Environment configuration with redacted credentials and conservative bounds."""
```

Document the purpose and behavior of `module`.

### Line 2

```text

```

Separate logical steps without changing execution.

### Line 3

```text
import os
```

Load dependencies: `os`. At module initialization.

### Line 4

```text
import re
```

Load dependencies: `re`. At module initialization.

### Line 5

```text

```

Separate logical steps without changing execution.

### Line 6

```text
from pydantic import BaseModel, ConfigDict, Field, SecretStr, model_validator
```

Import `BaseModel, ConfigDict, Field, SecretStr, model_validator` from `pydantic`. At module initialization.

### Line 7

```text

```

Separate logical steps without changing execution.

### Line 8

```text

```

Separate logical steps without changing execution.

### Line 9

```text
def identifier(value: str) -> str:
```

Define `identifier(value: str)` with return type `str`.

### Line 10

```text
    if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]{0,62}", value):
```

Select the branch using `not re.fullmatch(r"&#91;A-Za-z_&#93;&#91;A-Za-z0-9_&#93;{0,62}", value)`. Within `identifier`.

### Line 11

```text
        raise ValueError("identifier must contain only letters, digits, and underscores")
```

Stop this path with `ValueError("identifier must contain only letters, digits, and underscores")`; preserve the failure rather than reporting success. Within `identifier`.

### Line 12

```text
    return value
```

Return `value` to the caller. Within `identifier`.

### Line 13

```text

```

Separate logical steps without changing execution.

### Line 14

```text

```

Separate logical steps without changing execution.

### Line 15

```text
class FabricConfig(BaseModel):
```

Define `FabricConfig` with base contract `BaseModel`.

### Line 16

```text
    model_config = ConfigDict(extra="forbid", frozen=True)
```

Set `model_config` from `ConfigDict(extra="forbid", frozen=True)`. Within `FabricConfig`.

### Line 17

```text
    host: str = "127.0.0.1"
```

Declare `host` as `str` with `"127.0.0.1"`. Within `FabricConfig`.

### Line 18

```text
    port: int = Field(default=18123, ge=1, le=65535)
```

Declare `port` as `int` with `Field(default=18123, ge=1, le=65535)`. Within `FabricConfig`.

### Line 19

```text
    username: str = "default"
```

Declare `username` as `str` with `"default"`. Within `FabricConfig`.

### Line 20

```text
    password: SecretStr = SecretStr("")
```

Declare `password` as `SecretStr` with `SecretStr("")`. Within `FabricConfig`.

### Line 21

```text
    database: str = "fabric"
```

Declare `database` as `str` with `"fabric"`. Within `FabricConfig`.

### Line 22

```text
    tenant_id: str = Field(default="demo", min_length=1, max_length=128)
```

Declare `tenant_id` as `str` with `Field(default="demo", min_length=1, max_length=128)`. Within `FabricConfig`.

### Line 23

```text
    secure: bool = False
```

Declare `secure` as `bool` with `False`. Within `FabricConfig`.

### Line 24

```text
    connect_timeout: int = Field(default=5, ge=1, le=60)
```

Declare `connect_timeout` as `int` with `Field(default=5, ge=1, le=60)`. Within `FabricConfig`.

### Line 25

```text
    timeout: int = Field(default=15, ge=1, le=300)
```

Declare `timeout` as `int` with `Field(default=15, ge=1, le=300)`. Within `FabricConfig`.

### Line 26

```text
    read_retries: int = Field(default=2, ge=0, le=5)
```

Declare `read_retries` as `int` with `Field(default=2, ge=0, le=5)`. Within `FabricConfig`.

### Line 27

```text
    batch_size: int = Field(default=1000, ge=1, le=100_000)
```

Declare `batch_size` as `int` with `Field(default=1000, ge=1, le=100_000)`. Within `FabricConfig`.

### Line 28

```text
    max_query_threads: int = Field(default=2, ge=1, le=16)
```

Declare `max_query_threads` as `int` with `Field(default=2, ge=1, le=16)`. Within `FabricConfig`.

### Line 29

```text
    max_concurrency: int = Field(default=4, ge=1, le=64)
```

Declare `max_concurrency` as `int` with `Field(default=4, ge=1, le=64)`. Within `FabricConfig`.

### Line 30

```text
    queue_capacity: int = Field(default=16, ge=1, le=1024)
```

Declare `queue_capacity` as `int` with `Field(default=16, ge=1, le=1024)`. Within `FabricConfig`.

### Line 31

```text
    dimensions: int = Field(default=384, ge=1, le=4096)
```

Declare `dimensions` as `int` with `Field(default=384, ge=1, le=4096)`. Within `FabricConfig`.

### Line 32

```text
    model_version: str = "BAAI/bge-small-en-v1.5@aa8f8b060edb00e03bfdd08813a2949946c8ba55"
```

Declare `model_version` as `str` with `"BAAI/bge-small-en-v1.5@aa8f8b060edb00e03bfdd08813a2949946c8ba55"`. Within `FabricConfig`.

### Line 33

```text

```

Separate logical steps without changing execution.

### Line 34

```text
    @model_validator(mode="after")
```

Apply a decorator to register or transform the following definition: `model_validator(mode="after")`.

### Line 35

```text
    def validate_config(self) -> "FabricConfig":
```

Define `validate_config(self)` with return type `"FabricConfig"`.

### Line 36

```text
        identifier(self.database)
```

Evaluate `identifier(self.database)` for its documented operation or side effect. Within `validate_config`.

### Line 37

```text
        if self.host not in {"localhost", "127.0.0.1", "::1", "database"} and not self.secure:
```

Select the branch using `self.host not in {"localhost", "127.0.0.1", "::1", "database"} and not self.secure`. Within `validate_config`.

### Line 38

```text
            raise ValueError("remote connections require verified TLS")
```

Stop this path with `ValueError("remote connections require verified TLS")`; preserve the failure rather than reporting success. Within `validate_config`.

### Line 39

```text
        return self
```

Return `self` to the caller. Within `validate_config`.

### Line 40

```text

```

Separate logical steps without changing execution.

### Line 41

```text
    @classmethod
```

Apply a decorator to register or transform the following definition: `classmethod`.

### Line 42

```text
    def from_env(cls) -> "FabricConfig":
```

Define `from_env(cls)` with return type `"FabricConfig"`.

### Line 43

```text
        mapping = {
```

Set `mapping` from `{             key: os.environ&#91;f"FABRIC_{key.upper()}"&#93;             for key in cls.model_fields             if f"FABRIC_{key.upper()}" in os.environ         }`. Within `from_env`.

### Line 44

```text
            key: os.environ[f"FABRIC_{key.upper()}"]
```

Set `mapping` from `{             key: os.environ&#91;f"FABRIC_{key.upper()}"&#93;             for key in cls.model_fields             if f"FABRIC_{key.upper()}" in os.environ         }`. Within `from_env`.

### Line 45

```text
            for key in cls.model_fields
```

Set `mapping` from `{             key: os.environ&#91;f"FABRIC_{key.upper()}"&#93;             for key in cls.model_fields             if f"FABRIC_{key.upper()}" in os.environ         }`. Within `from_env`.

### Line 46

```text
            if f"FABRIC_{key.upper()}" in os.environ
```

Set `mapping` from `{             key: os.environ&#91;f"FABRIC_{key.upper()}"&#93;             for key in cls.model_fields             if f"FABRIC_{key.upper()}" in os.environ         }`. Within `from_env`.

### Line 47

```text
        }
```

Close the multi-line expression for the surrounding statement. Within `from_env`.

### Line 48

```text
        return cls.model_validate(mapping)
```

Return `cls.model_validate(mapping)` to the caller. Within `from_env`.
