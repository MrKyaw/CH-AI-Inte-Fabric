"""Finite scheduler example: periodically run a tenant-scoped feature retrieval."""

import argparse
import time
from datetime import UTC, datetime

from ai_fabric import FabricClient, FabricConfig


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--iterations", type=int, default=3)
    parser.add_argument("--interval", type=float, default=1)
    args = parser.parse_args()
    if not 1 <= args.iterations <= 100 or not 0 <= args.interval <= 60:
        parser.error("iterations must be 1–100 and interval 0–60 seconds")
    with FabricClient(FabricConfig.from_env()) as client:
        for index in range(args.iterations):
            now = datetime.now(UTC)
            values = client.get_features_as_of(
                "example-entity", ["temperature"], at=now, available_at=now
            )
            print([value.model_dump(mode="json") for value in values])
            if index + 1 < args.iterations:
                time.sleep(args.interval)


if __name__ == "__main__":
    main()
