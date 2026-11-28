# `src/ai_fabric/embeddings.py`

Generated; edit the source or generator, then regenerate.

Purpose: local reproducible document representations.

SHA-256: `047d10a3a790d1beaa067f603aacdd2909f98577fdf48edd2bb5ad21e1433c59` · 68 source lines.

[Source](../../../../src/ai_fabric/embeddings.py) · [Walkthrough index](../../index.md)

### Line 1

```text
"""A local CPU embedding boundary; no hosted inference service or API key required."""
```

Document the purpose and behavior of `module`.

### Line 2

```text

```

Separate logical steps without changing execution.

### Line 3

```text
from __future__ import annotations
```

Import `annotations` from `__future__`. At module initialization.

### Line 4

```text

```

Separate logical steps without changing execution.

### Line 5

```text
from pathlib import Path
```

Import `Path` from `pathlib`. At module initialization.

### Line 6

```text
from typing import TYPE_CHECKING
```

Import `TYPE_CHECKING` from `typing`. At module initialization.

### Line 7

```text

```

Separate logical steps without changing execution.

### Line 8

```text
from ai_fabric.errors import FabricError
```

Import `FabricError` from `ai_fabric.errors`. At module initialization.

### Line 9

```text

```

Separate logical steps without changing execution.

### Line 10

```text
if TYPE_CHECKING:
```

Select the branch using `TYPE_CHECKING`. At module initialization.

### Line 11

```text
    from fastembed import TextEmbedding
```

Import `TextEmbedding` from `fastembed`. At module initialization.

### Line 12

```text

```

Separate logical steps without changing execution.

### Line 13

```text
MODEL = "BAAI/bge-small-en-v1.5"
```

Set `MODEL` from `"BAAI/bge-small-en-v1.5"`. At module initialization.

### Line 14

```text
REVISION = "aa8f8b060edb00e03bfdd08813a2949946c8ba55"
```

Set `REVISION` from `"aa8f8b060edb00e03bfdd08813a2949946c8ba55"`. At module initialization.

### Line 15

```text
MODEL_VERSION = f"{MODEL}@{REVISION}"
```

Set `MODEL_VERSION` from `f"{MODEL}@{REVISION}"`. At module initialization.

### Line 16

```text
DIMENSIONS = 384
```

Set `DIMENSIONS` from `384`. At module initialization.

### Line 17

```text

```

Separate logical steps without changing execution.

### Line 18

```text

```

Separate logical steps without changing execution.

### Line 19

```text
class LocalEmbedder:
```

Define `LocalEmbedder` with base contract `object`.

### Line 20

```text
    """FastEmbed's documented ONNX model, cached locally after the first download.
```

Document the purpose and behavior of `LocalEmbedder`.

### Line 21

```text

```

Separate logical steps without changing execution.

### Line 22

```text
    The immutable Hugging Face revision pins weights and tokenizer together.
```

Document the purpose and behavior of `LocalEmbedder`.

### Line 23

```text
    Never mix vectors produced by a changed artifact/model identity.
```

Document the purpose and behavior of `LocalEmbedder`.

### Line 24

```text
    """
```

Document the purpose and behavior of `LocalEmbedder`.

### Line 25

```text

```

Separate logical steps without changing execution.

### Line 26

```text
    def __init__(self, cache_dir: str | Path = ".runtime/models", *, offline: bool = False) -> None:
```

Define `__init__(self, cache_dir: str | Path='.runtime/models', *, offline: bool=False)` with return type `None`.

### Line 27

```text
        try:
```

Enter a protected operation with explicit exception or cleanup handling. Within `__init__`.

### Line 28

```text
            from fastembed import TextEmbedding
```

Import `TextEmbedding` from `fastembed`. Within `__init__`.

### Line 29

```text
            from huggingface_hub import snapshot_download
```

Import `snapshot_download` from `huggingface_hub`. Within `__init__`.

### Line 30

```text
        except ImportError:
```

Handle `ImportError` failures in the bounded recovery path. Within `__init__`.

### Line 31

```text
            raise FabricError("install the embeddings extra to use the local model") from None
```

Stop this path with `FabricError("install the embeddings extra to use the local model")`; preserve the failure rather than reporting success. Within `__init__`.

### Line 32

```text
        try:
```

Enter a protected operation with explicit exception or cleanup handling. Within `__init__`.

### Line 33

```text
            model_path = snapshot_download(
```

Set `model_path` from `snapshot_download(                 repo_id="qdrant/bge-small-en-v1.5-onnx-q",                 revision=REVISION,                 token=False,                 cache_dir=str(cache_dir),                 local_files_only=offline,                 allow_patterns=&#91;                     "model_optimized.onnx",                     "config.json",                     "tokenizer.json",                     "special_tokens_map.json",                     "tokenizer_config.json",                     "vocab.txt",                 &#93;,             )`. Within `__init__`.

### Line 34

```text
                repo_id="qdrant/bge-small-en-v1.5-onnx-q",
```

Set `model_path` from `snapshot_download(                 repo_id="qdrant/bge-small-en-v1.5-onnx-q",                 revision=REVISION,                 token=False,                 cache_dir=str(cache_dir),                 local_files_only=offline,                 allow_patterns=&#91;                     "model_optimized.onnx",                     "config.json",                     "tokenizer.json",                     "special_tokens_map.json",                     "tokenizer_config.json",                     "vocab.txt",                 &#93;,             )`. Within `__init__`.

### Line 35

```text
                revision=REVISION,
```

Set `model_path` from `snapshot_download(                 repo_id="qdrant/bge-small-en-v1.5-onnx-q",                 revision=REVISION,                 token=False,                 cache_dir=str(cache_dir),                 local_files_only=offline,                 allow_patterns=&#91;                     "model_optimized.onnx",                     "config.json",                     "tokenizer.json",                     "special_tokens_map.json",                     "tokenizer_config.json",                     "vocab.txt",                 &#93;,             )`. Within `__init__`.

### Line 36

```text
                token=False,
```

Set `model_path` from `snapshot_download(                 repo_id="qdrant/bge-small-en-v1.5-onnx-q",                 revision=REVISION,                 token=False,                 cache_dir=str(cache_dir),                 local_files_only=offline,                 allow_patterns=&#91;                     "model_optimized.onnx",                     "config.json",                     "tokenizer.json",                     "special_tokens_map.json",                     "tokenizer_config.json",                     "vocab.txt",                 &#93;,             )`. Within `__init__`.

### Line 37

```text
                cache_dir=str(cache_dir),
```

Set `model_path` from `snapshot_download(                 repo_id="qdrant/bge-small-en-v1.5-onnx-q",                 revision=REVISION,                 token=False,                 cache_dir=str(cache_dir),                 local_files_only=offline,                 allow_patterns=&#91;                     "model_optimized.onnx",                     "config.json",                     "tokenizer.json",                     "special_tokens_map.json",                     "tokenizer_config.json",                     "vocab.txt",                 &#93;,             )`. Within `__init__`.

### Line 38

```text
                local_files_only=offline,
```

Set `model_path` from `snapshot_download(                 repo_id="qdrant/bge-small-en-v1.5-onnx-q",                 revision=REVISION,                 token=False,                 cache_dir=str(cache_dir),                 local_files_only=offline,                 allow_patterns=&#91;                     "model_optimized.onnx",                     "config.json",                     "tokenizer.json",                     "special_tokens_map.json",                     "tokenizer_config.json",                     "vocab.txt",                 &#93;,             )`. Within `__init__`.

### Line 39

```text
                allow_patterns=[
```

Set `model_path` from `snapshot_download(                 repo_id="qdrant/bge-small-en-v1.5-onnx-q",                 revision=REVISION,                 token=False,                 cache_dir=str(cache_dir),                 local_files_only=offline,                 allow_patterns=&#91;                     "model_optimized.onnx",                     "config.json",                     "tokenizer.json",                     "special_tokens_map.json",                     "tokenizer_config.json",                     "vocab.txt",                 &#93;,             )`. Within `__init__`.

### Line 40

```text
                    "model_optimized.onnx",
```

Set `model_path` from `snapshot_download(                 repo_id="qdrant/bge-small-en-v1.5-onnx-q",                 revision=REVISION,                 token=False,                 cache_dir=str(cache_dir),                 local_files_only=offline,                 allow_patterns=&#91;                     "model_optimized.onnx",                     "config.json",                     "tokenizer.json",                     "special_tokens_map.json",                     "tokenizer_config.json",                     "vocab.txt",                 &#93;,             )`. Within `__init__`.

### Line 41

```text
                    "config.json",
```

Set `model_path` from `snapshot_download(                 repo_id="qdrant/bge-small-en-v1.5-onnx-q",                 revision=REVISION,                 token=False,                 cache_dir=str(cache_dir),                 local_files_only=offline,                 allow_patterns=&#91;                     "model_optimized.onnx",                     "config.json",                     "tokenizer.json",                     "special_tokens_map.json",                     "tokenizer_config.json",                     "vocab.txt",                 &#93;,             )`. Within `__init__`.

### Line 42

```text
                    "tokenizer.json",
```

Set `model_path` from `snapshot_download(                 repo_id="qdrant/bge-small-en-v1.5-onnx-q",                 revision=REVISION,                 token=False,                 cache_dir=str(cache_dir),                 local_files_only=offline,                 allow_patterns=&#91;                     "model_optimized.onnx",                     "config.json",                     "tokenizer.json",                     "special_tokens_map.json",                     "tokenizer_config.json",                     "vocab.txt",                 &#93;,             )`. Within `__init__`.

### Line 43

```text
                    "special_tokens_map.json",
```

Set `model_path` from `snapshot_download(                 repo_id="qdrant/bge-small-en-v1.5-onnx-q",                 revision=REVISION,                 token=False,                 cache_dir=str(cache_dir),                 local_files_only=offline,                 allow_patterns=&#91;                     "model_optimized.onnx",                     "config.json",                     "tokenizer.json",                     "special_tokens_map.json",                     "tokenizer_config.json",                     "vocab.txt",                 &#93;,             )`. Within `__init__`.

### Line 44

```text
                    "tokenizer_config.json",
```

Set `model_path` from `snapshot_download(                 repo_id="qdrant/bge-small-en-v1.5-onnx-q",                 revision=REVISION,                 token=False,                 cache_dir=str(cache_dir),                 local_files_only=offline,                 allow_patterns=&#91;                     "model_optimized.onnx",                     "config.json",                     "tokenizer.json",                     "special_tokens_map.json",                     "tokenizer_config.json",                     "vocab.txt",                 &#93;,             )`. Within `__init__`.

### Line 45

```text
                    "vocab.txt",
```

Set `model_path` from `snapshot_download(                 repo_id="qdrant/bge-small-en-v1.5-onnx-q",                 revision=REVISION,                 token=False,                 cache_dir=str(cache_dir),                 local_files_only=offline,                 allow_patterns=&#91;                     "model_optimized.onnx",                     "config.json",                     "tokenizer.json",                     "special_tokens_map.json",                     "tokenizer_config.json",                     "vocab.txt",                 &#93;,             )`. Within `__init__`.

### Line 46

```text
                ],
```

Close the multi-line expression for the surrounding statement. Within `__init__`.

### Line 47

```text
            )
```

Close the multi-line expression for the surrounding statement. Within `__init__`.

### Line 48

```text
            self._model: TextEmbedding = TextEmbedding(
```

Declare `self._model` as `TextEmbedding` with `TextEmbedding(                 model_name=MODEL,                 cache_dir=str(cache_dir),                 threads=2,                 local_files_only=True,                 specific_model_path=model_path,             )`. Within `__init__`.

### Line 49

```text
                model_name=MODEL,
```

Declare `self._model` as `TextEmbedding` with `TextEmbedding(                 model_name=MODEL,                 cache_dir=str(cache_dir),                 threads=2,                 local_files_only=True,                 specific_model_path=model_path,             )`. Within `__init__`.

### Line 50

```text
                cache_dir=str(cache_dir),
```

Declare `self._model` as `TextEmbedding` with `TextEmbedding(                 model_name=MODEL,                 cache_dir=str(cache_dir),                 threads=2,                 local_files_only=True,                 specific_model_path=model_path,             )`. Within `__init__`.

### Line 51

```text
                threads=2,
```

Declare `self._model` as `TextEmbedding` with `TextEmbedding(                 model_name=MODEL,                 cache_dir=str(cache_dir),                 threads=2,                 local_files_only=True,                 specific_model_path=model_path,             )`. Within `__init__`.

### Line 52

```text
                local_files_only=True,
```

Declare `self._model` as `TextEmbedding` with `TextEmbedding(                 model_name=MODEL,                 cache_dir=str(cache_dir),                 threads=2,                 local_files_only=True,                 specific_model_path=model_path,             )`. Within `__init__`.

### Line 53

```text
                specific_model_path=model_path,
```

Declare `self._model` as `TextEmbedding` with `TextEmbedding(                 model_name=MODEL,                 cache_dir=str(cache_dir),                 threads=2,                 local_files_only=True,                 specific_model_path=model_path,             )`. Within `__init__`.

### Line 54

```text
            )
```

Close the multi-line expression for the surrounding statement. Within `__init__`.

### Line 55

```text
        except Exception:
```

Handle `Exception` failures in the bounded recovery path. Within `__init__`.

### Line 56

```text
            raise FabricError(
```

Stop this path with `FabricError(                 "embedding model unavailable; download it once or verify the local cache"             )`; preserve the failure rather than reporting success. Within `__init__`.

### Line 57

```text
                "embedding model unavailable; download it once or verify the local cache"
```

Stop this path with `FabricError(                 "embedding model unavailable; download it once or verify the local cache"             )`; preserve the failure rather than reporting success. Within `__init__`.

### Line 58

```text
            ) from None
```

Close the multi-line expression for the surrounding statement. Within `__init__`.

### Line 59

```text

```

Separate logical steps without changing execution.

### Line 60

```text
    def embed(self, texts: list[str]) -> list[list[float]]:
```

Define `embed(self, texts: list&#91;str&#93;)` with return type `list&#91;list&#91;float&#93;&#93;`.

### Line 61

```text
        if not texts:
```

Select the branch using `not texts`. Within `embed`.

### Line 62

```text
            return []
```

Return `&#91;&#93;` to the caller. Within `embed`.

### Line 63

```text
        if any(not text.strip() or len(text) > 100_000 for text in texts):
```

Select the branch using `any(not text.strip() or len(text) > 100_000 for text in texts)`. Within `embed`.

### Line 64

```text
            raise ValueError("each embedding input must contain 1–100000 characters")
```

Stop this path with `ValueError("each embedding input must contain 1–100000 characters")`; preserve the failure rather than reporting success. Within `embed`.

### Line 65

```text
        try:
```

Enter a protected operation with explicit exception or cleanup handling. Within `embed`.

### Line 66

```text
            return [vector.tolist() for vector in self._model.embed(texts, batch_size=32)]
```

Return `&#91;vector.tolist() for vector in self._model.embed(texts, batch_size=32)&#93;` to the caller. Within `embed`.

### Line 67

```text
        except Exception:
```

Handle `Exception` failures in the bounded recovery path. Within `embed`.

### Line 68

```text
            raise FabricError("local embedding computation failed") from None
```

Stop this path with `FabricError("local embedding computation failed")`; preserve the failure rather than reporting success. Within `embed`.
