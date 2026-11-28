"""Explicit administrative schema initialization, separate from runtime API access."""

from ai_fabric.config import identifier


def statements(database: str) -> list[str]:
    db = identifier(database)
    return [
        f"CREATE DATABASE IF NOT EXISTS {db}",
        f"""CREATE TABLE IF NOT EXISTS {db}.documents (
        tenant_id String, document_id String, chunk_id String, text String,
        embedding Array(Float32), model_version String, metadata Map(String,String),
        version UInt64, ingested_at DateTime64(6, 'UTC'))
        ENGINE = ReplacingMergeTree(version)
        ORDER BY (tenant_id, model_version, document_id, chunk_id)""",
        f"""CREATE TABLE IF NOT EXISTS {db}.feature_events (
        tenant_id String, entity_id String, feature_name String,
        event_time DateTime64(6, 'UTC'), available_at DateTime64(6, 'UTC'),
        value Float64, version UInt64, event_id String)
        ENGINE = ReplacingMergeTree(version)
        ORDER BY (tenant_id, entity_id, feature_name, event_time, available_at, event_id)""",
    ]
