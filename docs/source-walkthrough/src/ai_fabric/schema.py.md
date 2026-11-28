# `src/ai_fabric/schema.py`

Generated; edit the source or generator, then regenerate.

Purpose: the behavior defined by this source file.

SHA-256: `8503b4e4c78717c1dc0ff1f3e388cb682e4251feb669560ae1f12469930b6d00` · 22 source lines.

[Source](../../../../src/ai_fabric/schema.py) · [Walkthrough index](../../index.md)

### Line 1

```text
"""Explicit administrative schema initialization, separate from runtime API access."""
```

Document the purpose and behavior of `module`.

### Line 2

```text

```

Separate logical steps without changing execution.

### Line 3

```text
from ai_fabric.config import identifier
```

Import `identifier` from `ai_fabric.config`. At module initialization.

### Line 4

```text

```

Separate logical steps without changing execution.

### Line 5

```text

```

Separate logical steps without changing execution.

### Line 6

```text
def statements(database: str) -> list[str]:
```

Define `statements(database: str)` with return type `list&#91;str&#93;`.

### Line 7

```text
    db = identifier(database)
```

Set `db` from `identifier(database)`. Within `statements`.

### Line 8

```text
    return [
```

Return `&#91;         f"CREATE DATABASE IF NOT EXISTS {db}",         f"""CREATE TABLE IF NOT EXISTS {db}.documents (         tenant_id String, document_id String, chunk_id String, text String,         embedding Array(Float32), model_version String, metadata Map(String,String),         version UInt64, ingested_at DateTime64(6, 'UTC'))         ENGINE = ReplacingMergeTree(version)         ORDER BY (tenant_id, model_version, document_id, chunk_id)""",         f"""CREATE TABLE IF NOT EXISTS {db}.feature_events (         tenant_id String, entity_id String, feature_name String,         event_time DateTime64(6, 'UTC'), available_at DateTime64(6, 'UTC'),         value Float64, version UInt64, event_id String)         ENGINE = ReplacingMergeTree(version)         ORDER BY (tenant_id, entity_id, feature_name, event_time, available_at, event_id)""",     &#93;` to the caller. Within `statements`.

### Line 9

```text
        f"CREATE DATABASE IF NOT EXISTS {db}",
```

Return `&#91;         f"CREATE DATABASE IF NOT EXISTS {db}",         f"""CREATE TABLE IF NOT EXISTS {db}.documents (         tenant_id String, document_id String, chunk_id String, text String,         embedding Array(Float32), model_version String, metadata Map(String,String),         version UInt64, ingested_at DateTime64(6, 'UTC'))         ENGINE = ReplacingMergeTree(version)         ORDER BY (tenant_id, model_version, document_id, chunk_id)""",         f"""CREATE TABLE IF NOT EXISTS {db}.feature_events (         tenant_id String, entity_id String, feature_name String,         event_time DateTime64(6, 'UTC'), available_at DateTime64(6, 'UTC'),         value Float64, version UInt64, event_id String)         ENGINE = ReplacingMergeTree(version)         ORDER BY (tenant_id, entity_id, feature_name, event_time, available_at, event_id)""",     &#93;` to the caller. Within `statements`.

### Line 10

```text
        f"""CREATE TABLE IF NOT EXISTS {db}.documents (
```

Return `&#91;         f"CREATE DATABASE IF NOT EXISTS {db}",         f"""CREATE TABLE IF NOT EXISTS {db}.documents (         tenant_id String, document_id String, chunk_id String, text String,         embedding Array(Float32), model_version String, metadata Map(String,String),         version UInt64, ingested_at DateTime64(6, 'UTC'))         ENGINE = ReplacingMergeTree(version)         ORDER BY (tenant_id, model_version, document_id, chunk_id)""",         f"""CREATE TABLE IF NOT EXISTS {db}.feature_events (         tenant_id String, entity_id String, feature_name String,         event_time DateTime64(6, 'UTC'), available_at DateTime64(6, 'UTC'),         value Float64, version UInt64, event_id String)         ENGINE = ReplacingMergeTree(version)         ORDER BY (tenant_id, entity_id, feature_name, event_time, available_at, event_id)""",     &#93;` to the caller. Within `statements`.

### Line 11

```text
        tenant_id String, document_id String, chunk_id String, text String,
```

Return `&#91;         f"CREATE DATABASE IF NOT EXISTS {db}",         f"""CREATE TABLE IF NOT EXISTS {db}.documents (         tenant_id String, document_id String, chunk_id String, text String,         embedding Array(Float32), model_version String, metadata Map(String,String),         version UInt64, ingested_at DateTime64(6, 'UTC'))         ENGINE = ReplacingMergeTree(version)         ORDER BY (tenant_id, model_version, document_id, chunk_id)""",         f"""CREATE TABLE IF NOT EXISTS {db}.feature_events (         tenant_id String, entity_id String, feature_name String,         event_time DateTime64(6, 'UTC'), available_at DateTime64(6, 'UTC'),         value Float64, version UInt64, event_id String)         ENGINE = ReplacingMergeTree(version)         ORDER BY (tenant_id, entity_id, feature_name, event_time, available_at, event_id)""",     &#93;` to the caller. Within `statements`.

### Line 12

```text
        embedding Array(Float32), model_version String, metadata Map(String,String),
```

Return `&#91;         f"CREATE DATABASE IF NOT EXISTS {db}",         f"""CREATE TABLE IF NOT EXISTS {db}.documents (         tenant_id String, document_id String, chunk_id String, text String,         embedding Array(Float32), model_version String, metadata Map(String,String),         version UInt64, ingested_at DateTime64(6, 'UTC'))         ENGINE = ReplacingMergeTree(version)         ORDER BY (tenant_id, model_version, document_id, chunk_id)""",         f"""CREATE TABLE IF NOT EXISTS {db}.feature_events (         tenant_id String, entity_id String, feature_name String,         event_time DateTime64(6, 'UTC'), available_at DateTime64(6, 'UTC'),         value Float64, version UInt64, event_id String)         ENGINE = ReplacingMergeTree(version)         ORDER BY (tenant_id, entity_id, feature_name, event_time, available_at, event_id)""",     &#93;` to the caller. Within `statements`.

### Line 13

```text
        version UInt64, ingested_at DateTime64(6, 'UTC'))
```

Return `&#91;         f"CREATE DATABASE IF NOT EXISTS {db}",         f"""CREATE TABLE IF NOT EXISTS {db}.documents (         tenant_id String, document_id String, chunk_id String, text String,         embedding Array(Float32), model_version String, metadata Map(String,String),         version UInt64, ingested_at DateTime64(6, 'UTC'))         ENGINE = ReplacingMergeTree(version)         ORDER BY (tenant_id, model_version, document_id, chunk_id)""",         f"""CREATE TABLE IF NOT EXISTS {db}.feature_events (         tenant_id String, entity_id String, feature_name String,         event_time DateTime64(6, 'UTC'), available_at DateTime64(6, 'UTC'),         value Float64, version UInt64, event_id String)         ENGINE = ReplacingMergeTree(version)         ORDER BY (tenant_id, entity_id, feature_name, event_time, available_at, event_id)""",     &#93;` to the caller. Within `statements`.

### Line 14

```text
        ENGINE = ReplacingMergeTree(version)
```

Return `&#91;         f"CREATE DATABASE IF NOT EXISTS {db}",         f"""CREATE TABLE IF NOT EXISTS {db}.documents (         tenant_id String, document_id String, chunk_id String, text String,         embedding Array(Float32), model_version String, metadata Map(String,String),         version UInt64, ingested_at DateTime64(6, 'UTC'))         ENGINE = ReplacingMergeTree(version)         ORDER BY (tenant_id, model_version, document_id, chunk_id)""",         f"""CREATE TABLE IF NOT EXISTS {db}.feature_events (         tenant_id String, entity_id String, feature_name String,         event_time DateTime64(6, 'UTC'), available_at DateTime64(6, 'UTC'),         value Float64, version UInt64, event_id String)         ENGINE = ReplacingMergeTree(version)         ORDER BY (tenant_id, entity_id, feature_name, event_time, available_at, event_id)""",     &#93;` to the caller. Within `statements`.

### Line 15

```text
        ORDER BY (tenant_id, model_version, document_id, chunk_id)""",
```

Return `&#91;         f"CREATE DATABASE IF NOT EXISTS {db}",         f"""CREATE TABLE IF NOT EXISTS {db}.documents (         tenant_id String, document_id String, chunk_id String, text String,         embedding Array(Float32), model_version String, metadata Map(String,String),         version UInt64, ingested_at DateTime64(6, 'UTC'))         ENGINE = ReplacingMergeTree(version)         ORDER BY (tenant_id, model_version, document_id, chunk_id)""",         f"""CREATE TABLE IF NOT EXISTS {db}.feature_events (         tenant_id String, entity_id String, feature_name String,         event_time DateTime64(6, 'UTC'), available_at DateTime64(6, 'UTC'),         value Float64, version UInt64, event_id String)         ENGINE = ReplacingMergeTree(version)         ORDER BY (tenant_id, entity_id, feature_name, event_time, available_at, event_id)""",     &#93;` to the caller. Within `statements`.

### Line 16

```text
        f"""CREATE TABLE IF NOT EXISTS {db}.feature_events (
```

Return `&#91;         f"CREATE DATABASE IF NOT EXISTS {db}",         f"""CREATE TABLE IF NOT EXISTS {db}.documents (         tenant_id String, document_id String, chunk_id String, text String,         embedding Array(Float32), model_version String, metadata Map(String,String),         version UInt64, ingested_at DateTime64(6, 'UTC'))         ENGINE = ReplacingMergeTree(version)         ORDER BY (tenant_id, model_version, document_id, chunk_id)""",         f"""CREATE TABLE IF NOT EXISTS {db}.feature_events (         tenant_id String, entity_id String, feature_name String,         event_time DateTime64(6, 'UTC'), available_at DateTime64(6, 'UTC'),         value Float64, version UInt64, event_id String)         ENGINE = ReplacingMergeTree(version)         ORDER BY (tenant_id, entity_id, feature_name, event_time, available_at, event_id)""",     &#93;` to the caller. Within `statements`.

### Line 17

```text
        tenant_id String, entity_id String, feature_name String,
```

Return `&#91;         f"CREATE DATABASE IF NOT EXISTS {db}",         f"""CREATE TABLE IF NOT EXISTS {db}.documents (         tenant_id String, document_id String, chunk_id String, text String,         embedding Array(Float32), model_version String, metadata Map(String,String),         version UInt64, ingested_at DateTime64(6, 'UTC'))         ENGINE = ReplacingMergeTree(version)         ORDER BY (tenant_id, model_version, document_id, chunk_id)""",         f"""CREATE TABLE IF NOT EXISTS {db}.feature_events (         tenant_id String, entity_id String, feature_name String,         event_time DateTime64(6, 'UTC'), available_at DateTime64(6, 'UTC'),         value Float64, version UInt64, event_id String)         ENGINE = ReplacingMergeTree(version)         ORDER BY (tenant_id, entity_id, feature_name, event_time, available_at, event_id)""",     &#93;` to the caller. Within `statements`.

### Line 18

```text
        event_time DateTime64(6, 'UTC'), available_at DateTime64(6, 'UTC'),
```

Return `&#91;         f"CREATE DATABASE IF NOT EXISTS {db}",         f"""CREATE TABLE IF NOT EXISTS {db}.documents (         tenant_id String, document_id String, chunk_id String, text String,         embedding Array(Float32), model_version String, metadata Map(String,String),         version UInt64, ingested_at DateTime64(6, 'UTC'))         ENGINE = ReplacingMergeTree(version)         ORDER BY (tenant_id, model_version, document_id, chunk_id)""",         f"""CREATE TABLE IF NOT EXISTS {db}.feature_events (         tenant_id String, entity_id String, feature_name String,         event_time DateTime64(6, 'UTC'), available_at DateTime64(6, 'UTC'),         value Float64, version UInt64, event_id String)         ENGINE = ReplacingMergeTree(version)         ORDER BY (tenant_id, entity_id, feature_name, event_time, available_at, event_id)""",     &#93;` to the caller. Within `statements`.

### Line 19

```text
        value Float64, version UInt64, event_id String)
```

Return `&#91;         f"CREATE DATABASE IF NOT EXISTS {db}",         f"""CREATE TABLE IF NOT EXISTS {db}.documents (         tenant_id String, document_id String, chunk_id String, text String,         embedding Array(Float32), model_version String, metadata Map(String,String),         version UInt64, ingested_at DateTime64(6, 'UTC'))         ENGINE = ReplacingMergeTree(version)         ORDER BY (tenant_id, model_version, document_id, chunk_id)""",         f"""CREATE TABLE IF NOT EXISTS {db}.feature_events (         tenant_id String, entity_id String, feature_name String,         event_time DateTime64(6, 'UTC'), available_at DateTime64(6, 'UTC'),         value Float64, version UInt64, event_id String)         ENGINE = ReplacingMergeTree(version)         ORDER BY (tenant_id, entity_id, feature_name, event_time, available_at, event_id)""",     &#93;` to the caller. Within `statements`.

### Line 20

```text
        ENGINE = ReplacingMergeTree(version)
```

Return `&#91;         f"CREATE DATABASE IF NOT EXISTS {db}",         f"""CREATE TABLE IF NOT EXISTS {db}.documents (         tenant_id String, document_id String, chunk_id String, text String,         embedding Array(Float32), model_version String, metadata Map(String,String),         version UInt64, ingested_at DateTime64(6, 'UTC'))         ENGINE = ReplacingMergeTree(version)         ORDER BY (tenant_id, model_version, document_id, chunk_id)""",         f"""CREATE TABLE IF NOT EXISTS {db}.feature_events (         tenant_id String, entity_id String, feature_name String,         event_time DateTime64(6, 'UTC'), available_at DateTime64(6, 'UTC'),         value Float64, version UInt64, event_id String)         ENGINE = ReplacingMergeTree(version)         ORDER BY (tenant_id, entity_id, feature_name, event_time, available_at, event_id)""",     &#93;` to the caller. Within `statements`.

### Line 21

```text
        ORDER BY (tenant_id, entity_id, feature_name, event_time, available_at, event_id)""",
```

Return `&#91;         f"CREATE DATABASE IF NOT EXISTS {db}",         f"""CREATE TABLE IF NOT EXISTS {db}.documents (         tenant_id String, document_id String, chunk_id String, text String,         embedding Array(Float32), model_version String, metadata Map(String,String),         version UInt64, ingested_at DateTime64(6, 'UTC'))         ENGINE = ReplacingMergeTree(version)         ORDER BY (tenant_id, model_version, document_id, chunk_id)""",         f"""CREATE TABLE IF NOT EXISTS {db}.feature_events (         tenant_id String, entity_id String, feature_name String,         event_time DateTime64(6, 'UTC'), available_at DateTime64(6, 'UTC'),         value Float64, version UInt64, event_id String)         ENGINE = ReplacingMergeTree(version)         ORDER BY (tenant_id, entity_id, feature_name, event_time, available_at, event_id)""",     &#93;` to the caller. Within `statements`.

### Line 22

```text
    ]
```

Close the multi-line expression for the surrounding statement. Within `statements`.
