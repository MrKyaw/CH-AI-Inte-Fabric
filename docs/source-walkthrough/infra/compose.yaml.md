# `infra/compose.yaml`

Generated; edit the source or generator, then regenerate.

Purpose: the behavior defined by this source file.

SHA-256: `b3604da582d3a49e7fd6681fdd807f3ad0dbf2bbf2122e5d2a38dae7d1e6e8cf` · 92 source lines.

[Source](../../../infra/compose.yaml) · [Walkthrough index](../index.md)

### Line 1

```text
name: ai-fabric
```

Set `name` to `ai-fabric` in `root`.

### Line 2

```text
services:
```

Begin the `services` configuration group.

### Line 3

```text
  database:
```

Begin the `database` configuration group.

### Line 4

```text
    image: clickhouse/clickhouse-server@sha256:0152dd511befe6a2c2ef53e930726179669b08116da78500b37c51c96ff5ee77
```

Set `image` to `clickhouse/clickhouse-server@sha256:0152dd511befe6a2c2ef53e930726179669b08116da78500b37c51c96ff5ee77` in `database`.

### Line 5

```text
    ports: ["127.0.0.1:18123:8123"]
```

Set `ports` to `&#91;"127.0.0.1:18123:8123"&#93;` in `database`.

### Line 6

```text
    environment:
```

Begin the `environment` configuration group.

### Line 7

```text
      CLICKHOUSE_SKIP_USER_SETUP: "1"
```

Set `CLICKHOUSE_SKIP_USER_SETUP` to `"1"` in `environment`.

### Line 8

```text
    volumes:
```

Begin the `volumes` configuration group.

### Line 9

```text
      - ./database.xml:/etc/clickhouse-server/config.d/fabric.xml:ro
```

Set `- ./database.xml` to `/etc/clickhouse-server/config.d/fabric.xml:ro` in `volumes`.

### Line 10

```text
      - ./users.xml:/etc/clickhouse-server/users.d/fabric.xml:ro
```

Set `- ./users.xml` to `/etc/clickhouse-server/users.d/fabric.xml:ro` in `volumes`.

### Line 11

```text
    mem_limit: 2g
```

Set `mem_limit` to `2g` in `volumes`.

### Line 12

```text
    cpus: 2
```

Set `cpus` to `2` in `volumes`.

### Line 13

```text
    healthcheck:
```

Begin the `healthcheck` configuration group.

### Line 14

```text
      test: ["CMD", "clickhouse-client", "--query", "SELECT 1"]
```

Set `test` to `&#91;"CMD", "clickhouse-client", "--query", "SELECT 1"&#93;` in `healthcheck`.

### Line 15

```text
      interval: 5s
```

Set `interval` to `5s` in `healthcheck`.

### Line 16

```text
      timeout: 5s
```

Set `timeout` to `5s` in `healthcheck`.

### Line 17

```text
      retries: 30
```

Set `retries` to `30` in `healthcheck`.

### Line 18

```text
  kafka:
```

Begin the `kafka` configuration group.

### Line 19

```text
    profiles: [streaming]
```

Set `profiles` to `&#91;streaming&#93;` in `kafka`.

### Line 20

```text
    image: apache/kafka@sha256:3f7b939115cd4872e9cee9369d80bd69712fde55f9902f46d793f64848dedc75
```

Set `image` to `apache/kafka@sha256:3f7b939115cd4872e9cee9369d80bd69712fde55f9902f46d793f64848dedc75` in `kafka`.

### Line 21

```text
    ports: ["127.0.0.1:19092:19092"]
```

Set `ports` to `&#91;"127.0.0.1:19092:19092"&#93;` in `kafka`.

### Line 22

```text
    environment:
```

Begin the `environment` configuration group.

### Line 23

```text
      KAFKA_NODE_ID: "1"
```

Set `KAFKA_NODE_ID` to `"1"` in `environment`.

### Line 24

```text
      KAFKA_PROCESS_ROLES: broker,controller
```

Set `KAFKA_PROCESS_ROLES` to `broker,controller` in `environment`.

### Line 25

```text
      KAFKA_CONTROLLER_QUORUM_VOTERS: 1@localhost:9093
```

Set `KAFKA_CONTROLLER_QUORUM_VOTERS` to `1@localhost:9093` in `environment`.

### Line 26

```text
      KAFKA_LISTENERS: CONTROLLER://:9093,INTERNAL://:9092,EXTERNAL://:19092
```

Set `KAFKA_LISTENERS` to `CONTROLLER://:9093,INTERNAL://:9092,EXTERNAL://:19092` in `environment`.

### Line 27

```text
      KAFKA_ADVERTISED_LISTENERS: INTERNAL://kafka:9092,EXTERNAL://127.0.0.1:19092
```

Set `KAFKA_ADVERTISED_LISTENERS` to `INTERNAL://kafka:9092,EXTERNAL://127.0.0.1:19092` in `environment`.

### Line 28

```text
      KAFKA_LISTENER_SECURITY_PROTOCOL_MAP: CONTROLLER:PLAINTEXT,INTERNAL:PLAINTEXT,EXTERNAL:PLAINTEXT
```

Set `KAFKA_LISTENER_SECURITY_PROTOCOL_MAP` to `CONTROLLER:PLAINTEXT,INTERNAL:PLAINTEXT,EXTERNAL:PLAINTEXT` in `environment`.

### Line 29

```text
      KAFKA_INTER_BROKER_LISTENER_NAME: INTERNAL
```

Set `KAFKA_INTER_BROKER_LISTENER_NAME` to `INTERNAL` in `environment`.

### Line 30

```text
      KAFKA_CONTROLLER_LISTENER_NAMES: CONTROLLER
```

Set `KAFKA_CONTROLLER_LISTENER_NAMES` to `CONTROLLER` in `environment`.

### Line 31

```text
      KAFKA_OFFSETS_TOPIC_REPLICATION_FACTOR: "1"
```

Set `KAFKA_OFFSETS_TOPIC_REPLICATION_FACTOR` to `"1"` in `environment`.

### Line 32

```text
      KAFKA_TRANSACTION_STATE_LOG_REPLICATION_FACTOR: "1"
```

Set `KAFKA_TRANSACTION_STATE_LOG_REPLICATION_FACTOR` to `"1"` in `environment`.

### Line 33

```text
      KAFKA_TRANSACTION_STATE_LOG_MIN_ISR: "1"
```

Set `KAFKA_TRANSACTION_STATE_LOG_MIN_ISR` to `"1"` in `environment`.

### Line 34

```text
      KAFKA_GROUP_INITIAL_REBALANCE_DELAY_MS: "0"
```

Set `KAFKA_GROUP_INITIAL_REBALANCE_DELAY_MS` to `"0"` in `environment`.

### Line 35

```text
      KAFKA_HEAP_OPTS: -Xmx384m -Xms128m
```

Set `KAFKA_HEAP_OPTS` to `-Xmx384m -Xms128m` in `environment`.

### Line 36

```text
    mem_limit: 768m
```

Set `mem_limit` to `768m` in `environment`.

### Line 37

```text
    healthcheck:
```

Begin the `healthcheck` configuration group.

### Line 38

```text
      test: [CMD-SHELL, "/opt/kafka/bin/kafka-topics.sh --bootstrap-server localhost:9092 --list"]
```

Set `test` to `&#91;CMD-SHELL, "/opt/kafka/bin/kafka-topics.sh --bootstrap-server localhost:9092 --list"&#93;` in `healthcheck`.

### Line 39

```text
      interval: 10s
```

Set `interval` to `10s` in `healthcheck`.

### Line 40

```text
      timeout: 10s
```

Set `timeout` to `10s` in `healthcheck`.

### Line 41

```text
      retries: 30
```

Set `retries` to `30` in `healthcheck`.

### Line 42

```text
  api:
```

Begin the `api` configuration group.

### Line 43

```text
    profiles: [app, workflows]
```

Set `profiles` to `&#91;app, workflows&#93;` in `api`.

### Line 44

```text
    build:
```

Begin the `build` configuration group.

### Line 45

```text
      context: ..
```

Set `context` to `..` in `build`.

### Line 46

```text
      dockerfile: Dockerfile
```

Set `dockerfile` to `Dockerfile` in `build`.

### Line 47

```text
    ports: ["127.0.0.1:18080:18080"]
```

Set `ports` to `&#91;"127.0.0.1:18080:18080"&#93;` in `build`.

### Line 48

```text
    depends_on:
```

Begin the `depends_on` configuration group.

### Line 49

```text
      database:
```

Begin the `database` configuration group.

### Line 50

```text
        condition: service_healthy
```

Set `condition` to `service_healthy` in `database`.

### Line 51

```text
    environment:
```

Begin the `environment` configuration group.

### Line 52

```text
      FABRIC_HOST: database
```

Set `FABRIC_HOST` to `database` in `environment`.

### Line 53

```text
      FABRIC_PORT: "8123"
```

Set `FABRIC_PORT` to `"8123"` in `environment`.

### Line 54

```text
      FABRIC_DIMENSIONS: "3"
```

Set `FABRIC_DIMENSIONS` to `"3"` in `environment`.

### Line 55

```text
      FABRIC_MODEL_VERSION: test
```

Set `FABRIC_MODEL_VERSION` to `test` in `environment`.

### Line 56

```text
      OTEL_EXPORTER_OTLP_ENDPOINT: ${OTEL_EXPORTER_OTLP_ENDPOINT:-}
```

Set `OTEL_EXPORTER_OTLP_ENDPOINT` to `${OTEL_EXPORTER_OTLP_ENDPOINT:-}` in `environment`.

### Line 57

```text
      # Public synthetic fixture credential; replace for anything beyond local examples.
```

Document configuration intent: Public synthetic fixture credential; replace for anything beyond local examples.

### Line 58

```text
      FABRIC_API_TOKENS: '{"demo-token-123456789":"demo"}'
```

Set `FABRIC_API_TOKENS` to `'{"demo-token-123456789":"demo"}'` in `environment`.

### Line 59

```text
    mem_limit: 512m
```

Set `mem_limit` to `512m` in `environment`.

### Line 60

```text
    healthcheck:
```

Begin the `healthcheck` configuration group.

### Line 61

```text
      test: [CMD, /app/.venv/bin/python, -c, "import urllib.request; urllib.request.urlopen('http://localhost:18080/health', timeout=3)"]
```

Set `test` to `&#91;CMD, /app/.venv/bin/python, -c, "import urllib.request; urllib.request.urlopen('http://localhost:18080/health', timeout=3)"&#93;` in `healthcheck`.

### Line 62

```text
      interval: 5s
```

Set `interval` to `5s` in `healthcheck`.

### Line 63

```text
      timeout: 5s
```

Set `timeout` to `5s` in `healthcheck`.

### Line 64

```text
      retries: 20
```

Set `retries` to `20` in `healthcheck`.

### Line 65

```text
  collector:
```

Begin the `collector` configuration group.

### Line 66

```text
    profiles: [telemetry]
```

Set `profiles` to `&#91;telemetry&#93;` in `collector`.

### Line 67

```text
    image: otel/opentelemetry-collector-contrib@sha256:e39311df1f3d941923c00da79ac7ba6269124a870ee87e3c3ad24d60f8aee4d2
```

Set `image` to `otel/opentelemetry-collector-contrib@sha256:e39311df1f3d941923c00da79ac7ba6269124a870ee87e3c3ad24d60f8aee4d2` in `collector`.

### Line 68

```text
    command: [--config=/etc/otel/config.yaml]
```

Set `command` to `&#91;--config=/etc/otel/config.yaml&#93;` in `collector`.

### Line 69

```text
    volumes:
```

Begin the `volumes` configuration group.

### Line 70

```text
      - ./otel.yaml:/etc/otel/config.yaml:ro
```

Set `- ./otel.yaml` to `/etc/otel/config.yaml:ro` in `volumes`.

### Line 71

```text
    ports: ["127.0.0.1:14318:4318"]
```

Set `ports` to `&#91;"127.0.0.1:14318:4318"&#93;` in `volumes`.

### Line 72

```text
    mem_limit: 256m
```

Set `mem_limit` to `256m` in `volumes`.

### Line 73

```text
  n8n:
```

Begin the `n8n` configuration group.

### Line 74

```text
    profiles: [workflows]
```

Set `profiles` to `&#91;workflows&#93;` in `n8n`.

### Line 75

```text
    image: n8nio/n8n@sha256:9a83f64039070a846723cdf7d95b85db9ad1e6fadb38cad1ca12eceb04e04f33
```

Set `image` to `n8nio/n8n@sha256:9a83f64039070a846723cdf7d95b85db9ad1e6fadb38cad1ca12eceb04e04f33` in `n8n`.

### Line 76

```text
    entrypoint: [/bin/sh]
```

Set `entrypoint` to `&#91;/bin/sh&#93;` in `n8n`.

### Line 77

```text
    command: [/workflows/run.sh]
```

Set `command` to `&#91;/workflows/run.sh&#93;` in `n8n`.

### Line 78

```text
    depends_on:
```

Begin the `depends_on` configuration group.

### Line 79

```text
      api:
```

Begin the `api` configuration group.

### Line 80

```text
        condition: service_healthy
```

Set `condition` to `service_healthy` in `api`.

### Line 81

```text
    environment:
```

Begin the `environment` configuration group.

### Line 82

```text
      FABRIC_DEMO_TOKEN: demo-token-123456789
```

Set `FABRIC_DEMO_TOKEN` to `demo-token-123456789` in `environment`.

### Line 83

```text
      N8N_BLOCK_ENV_ACCESS_IN_NODE: "false"
```

Set `N8N_BLOCK_ENV_ACCESS_IN_NODE` to `"false"` in `environment`.

### Line 84

```text
      N8N_DIAGNOSTICS_ENABLED: "false"
```

Set `N8N_DIAGNOSTICS_ENABLED` to `"false"` in `environment`.

### Line 85

```text
      N8N_VERSION_NOTIFICATIONS_ENABLED: "false"
```

Set `N8N_VERSION_NOTIFICATIONS_ENABLED` to `"false"` in `environment`.

### Line 86

```text
      N8N_LOG_LEVEL: info
```

Set `N8N_LOG_LEVEL` to `info` in `environment`.

### Line 87

```text
      N8N_COMMUNITY_PACKAGES_ENABLED: "false"
```

Set `N8N_COMMUNITY_PACKAGES_ENABLED` to `"false"` in `environment`.

### Line 88

```text
      NODES_INCLUDE: '["n8n-nodes-base.manualTrigger","n8n-nodes-base.httpRequest"]'
```

Set `NODES_INCLUDE` to `'&#91;"n8n-nodes-base.manualTrigger","n8n-nodes-base.httpRequest"&#93;'` in `environment`.

### Line 89

```text
    volumes:
```

Begin the `volumes` configuration group.

### Line 90

```text
      - ../examples/n8n-workflow.json:/workflows/demo.json:ro
```

Set `- ../examples/n8n-workflow.json` to `/workflows/demo.json:ro` in `volumes`.

### Line 91

```text
      - ./run-workflow.sh:/workflows/run.sh:ro
```

Set `- ./run-workflow.sh` to `/workflows/run.sh:ro` in `volumes`.

### Line 92

```text
    mem_limit: 1g
```

Set `mem_limit` to `1g` in `volumes`.
