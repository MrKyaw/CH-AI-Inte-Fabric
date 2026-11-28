"""Model boundary failures are explicit; these do not measure real model quality."""

from pathlib import Path
from types import SimpleNamespace
from typing import Any

import pytest

from ai_fabric.embeddings import LocalEmbedder
from ai_fabric.errors import FabricError


def test_offline_missing_model_is_actionable(tmp_path: Path) -> None:
    with pytest.raises(FabricError, match="download it once"):
        LocalEmbedder(cache_dir=tmp_path, offline=True)


def test_invalid_inputs_and_computation_failure_are_bounded() -> None:
    embedder = object.__new__(LocalEmbedder)
    assert embedder.embed([]) == []
    with pytest.raises(ValueError, match="characters"):
        embedder.embed([" " * 10])
    with pytest.raises(ValueError, match="characters"):
        embedder.embed(["x" * 100_001])

    def failed(*args: Any, **kwargs: Any) -> Any:
        raise RuntimeError("private inference details")

    embedder._model = SimpleNamespace(embed=failed)  # type: ignore[assignment]
    with pytest.raises(FabricError, match="computation failed") as error:
        embedder.embed(["valid input"])
    assert "private" not in str(error.value)
