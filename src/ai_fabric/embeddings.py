"""A local CPU embedding boundary; no hosted inference service or API key required."""

from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING

from ai_fabric.errors import FabricError

if TYPE_CHECKING:
    from fastembed import TextEmbedding

MODEL = "BAAI/bge-small-en-v1.5"
REVISION = "aa8f8b060edb00e03bfdd08813a2949946c8ba55"
MODEL_VERSION = f"{MODEL}@{REVISION}"
DIMENSIONS = 384


class LocalEmbedder:
    """FastEmbed's documented ONNX model, cached locally after the first download.

    The immutable Hugging Face revision pins weights and tokenizer together.
    Never mix vectors produced by a changed artifact/model identity.
    """

    def __init__(self, cache_dir: str | Path = ".runtime/models", *, offline: bool = False) -> None:
        try:
            from fastembed import TextEmbedding
            from huggingface_hub import snapshot_download
        except ImportError:
            raise FabricError("install the embeddings extra to use the local model") from None
        try:
            model_path = snapshot_download(
                repo_id="qdrant/bge-small-en-v1.5-onnx-q",
                revision=REVISION,
                token=False,
                cache_dir=str(cache_dir),
                local_files_only=offline,
                allow_patterns=[
                    "model_optimized.onnx",
                    "config.json",
                    "tokenizer.json",
                    "special_tokens_map.json",
                    "tokenizer_config.json",
                    "vocab.txt",
                ],
            )
            self._model: TextEmbedding = TextEmbedding(
                model_name=MODEL,
                cache_dir=str(cache_dir),
                threads=2,
                local_files_only=True,
                specific_model_path=model_path,
            )
        except Exception:
            raise FabricError(
                "embedding model unavailable; download it once or verify the local cache"
            ) from None

    def embed(self, texts: list[str]) -> list[list[float]]:
        if not texts:
            return []
        if any(not text.strip() or len(text) > 100_000 for text in texts):
            raise ValueError("each embedding input must contain 1–100000 characters")
        try:
            return [vector.tolist() for vector in self._model.embed(texts, batch_size=32)]
        except Exception:
            raise FabricError("local embedding computation failed") from None
