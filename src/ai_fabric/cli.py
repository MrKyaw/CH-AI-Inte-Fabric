"""Scriptable local workflows; JSON output keeps examples composable."""

import argparse
import json
import os
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

from ai_fabric import Document, FabricClient, FabricConfig, FabricError, FeatureEvent


def main() -> None:
    parser = argparse.ArgumentParser(prog="fabric", description="AI Integration Fabric")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("init", help="initialize schema with administrative credentials")
    for command in ("ingest", "features-load"):
        sub.add_parser(command).add_argument("file", type=Path)
    for command in ("search", "rag"):
        option = sub.add_parser(command)
        option.add_argument("--vector", required=True, type=json.loads)
        option.add_argument("--k", default=5, type=int)
    option = sub.add_parser("features-as-of")
    option.add_argument("--entity", required=True)
    option.add_argument("--at", required=True, type=datetime.fromisoformat)
    option.add_argument("--names", required=True, nargs="+")
    option = sub.add_parser("serve")
    option.add_argument("--port", type=int, default=18080)
    option.add_argument("--host", default="127.0.0.1")
    args = parser.parse_args()
    if endpoint := os.environ.get("OTEL_EXPORTER_OTLP_ENDPOINT"):
        from ai_fabric.telemetry import configure_telemetry

        configure_telemetry(endpoint)
    try:
        if args.command == "serve":
            import uvicorn

            from ai_fabric.api import create_app

            config = FabricConfig.from_env()
            uvicorn.run(
                create_app(config),
                host=args.host,
                port=args.port,
                limit_concurrency=config.max_concurrency + config.queue_capacity,
            )
            return
        config = FabricConfig.from_env()
        if args.command == "init":
            config = config.model_copy(update={"database": "default"})
        output: Any
        with FabricClient(config) as client:
            if args.command == "init":
                from ai_fabric.schema import statements

                for sql in statements(FabricConfig.from_env().database):
                    client.command(sql)
                output = {"status": "initialized"}
            elif args.command == "ingest":
                output = client.insert_documents(
                    [Document.model_validate(row) for row in json.loads(args.file.read_text())]
                ).model_dump(mode="json")
            elif args.command == "features-load":
                output = client.insert_features(
                    [FeatureEvent.model_validate(row) for row in json.loads(args.file.read_text())]
                ).model_dump(mode="json")
            elif args.command == "features-as-of":
                output = [
                    row.model_dump(mode="json")
                    for row in client.get_features_as_of(args.entity, args.names, at=args.at)
                ]
            elif args.command == "search":
                output = [
                    hit.model_dump(mode="json")
                    for hit in client.search_vectors(args.vector, k=args.k)
                ]
            else:
                from ai_fabric.rag import ExtractiveRag

                output = ExtractiveRag(client).answer(args.vector, k=args.k).model_dump(mode="json")
        print(json.dumps(output))
    except (FabricError, ValueError, OSError):
        print("operation failed; check configuration, input, and service health", file=sys.stderr)
        raise SystemExit(1) from None
