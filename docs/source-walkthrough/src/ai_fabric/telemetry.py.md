# `src/ai_fabric/telemetry.py`

Generated; edit the source or generator, then regenerate.

Purpose: payload-free operation observations.

SHA-256: `1784b408091839e6e86f4af7ce950de632a3d6ddd6f247629722e2c10b2bd857` · 61 source lines.

[Source](../../../../src/ai_fabric/telemetry.py) · [Walkthrough index](../../index.md)

### Line 1

```text
"""Payload-free OpenTelemetry instrumentation, inert without a configured provider."""
```

Document the purpose and behavior of `module`.

### Line 2

```text

```

Separate logical steps without changing execution.

### Line 3

```text
from collections.abc import Iterator
```

Import `Iterator` from `collections.abc`. At module initialization.

### Line 4

```text
from contextlib import contextmanager
```

Import `contextmanager` from `contextlib`. At module initialization.

### Line 5

```text
from time import monotonic
```

Import `monotonic` from `time`. At module initialization.

### Line 6

```text

```

Separate logical steps without changing execution.

### Line 7

```text
from opentelemetry import metrics, trace
```

Import `metrics, trace` from `opentelemetry`. At module initialization.

### Line 8

```text
from opentelemetry.trace import Status, StatusCode
```

Import `Status, StatusCode` from `opentelemetry.trace`. At module initialization.

### Line 9

```text

```

Separate logical steps without changing execution.

### Line 10

```text
tracer = trace.get_tracer("ai_fabric")
```

Set `tracer` from `trace.get_tracer("ai_fabric")`. At module initialization.

### Line 11

```text
meter = metrics.get_meter("ai_fabric")
```

Set `meter` from `metrics.get_meter("ai_fabric")`. At module initialization.

### Line 12

```text
duration = meter.create_histogram("fabric.operation.duration", unit="s")
```

Set `duration` from `meter.create_histogram("fabric.operation.duration", unit="s")`. At module initialization.

### Line 13

```text
failures = meter.create_counter("fabric.operation.failures")
```

Set `failures` from `meter.create_counter("fabric.operation.failures")`. At module initialization.

### Line 14

```text
batch_rows = meter.create_histogram("fabric.insert.rows", unit="{row}")
```

Set `batch_rows` from `meter.create_histogram("fabric.insert.rows", unit="{row}")`. At module initialization.

### Line 15

```text

```

Separate logical steps without changing execution.

### Line 16

```text

```

Separate logical steps without changing execution.

### Line 17

```text
@contextmanager
```

Complete Python expression syntax used by the surrounding operation.

### Line 18

```text
def operation(name: str) -> Iterator[None]:
```

Define `operation(name: str)` with return type `Iterator&#91;None&#93;`.

### Line 19

```text
    start = monotonic()
```

Set `start` from `monotonic()`. Within `operation`.

### Line 20

```text
    attributes = {"fabric.operation": name}
```

Set `attributes` from `{"fabric.operation": name}`. Within `operation`.

### Line 21

```text
    with tracer.start_as_current_span(
```

Enter resource context `tracer.start_as_current_span(         name, attributes=attributes, record_exception=False, set_status_on_exception=False     )` and run its cleanup on exit. Within `operation`.

### Line 22

```text
        name, attributes=attributes, record_exception=False, set_status_on_exception=False
```

Enter resource context `tracer.start_as_current_span(         name, attributes=attributes, record_exception=False, set_status_on_exception=False     )` and run its cleanup on exit. Within `operation`.

### Line 23

```text
    ) as span:
```

Close the multi-line expression for the surrounding statement. Within `operation`.

### Line 24

```text
        try:
```

Enter a protected operation with explicit exception or cleanup handling. Within `operation`.

### Line 25

```text
            yield
```

Evaluate `yield` for its documented operation or side effect. Within `operation`.

### Line 26

```text
        except BaseException:
```

Handle `BaseException` failures in the bounded recovery path. Within `operation`.

### Line 27

```text
            failures.add(1, attributes)
```

Evaluate `failures.add(1, attributes)` for its documented operation or side effect. Within `operation`.

### Line 28

```text
            span.set_status(Status(StatusCode.ERROR))
```

Evaluate `span.set_status(Status(StatusCode.ERROR))` for its documented operation or side effect. Within `operation`.

### Line 29

```text
            raise
```

Stop this path with `no value`; preserve the failure rather than reporting success. Within `operation`.

### Line 30

```text
        finally:
```

Enter a protected operation with explicit exception or cleanup handling. Within `operation`.

### Line 31

```text
            duration.record(monotonic() - start, attributes)
```

Evaluate `duration.record(monotonic() - start, attributes)` for its documented operation or side effect. Within `operation`.

### Line 32

```text

```

Separate logical steps without changing execution.

### Line 33

```text

```

Separate logical steps without changing execution.

### Line 34

```text
def configure_telemetry(endpoint: str) -> None:
```

Define `configure_telemetry(endpoint: str)` with return type `None`.

### Line 35

```text
    """Opt-in OTLP export; endpoint configuration belongs to the application owner."""
```

Document the purpose and behavior of `configure_telemetry`.

### Line 36

```text
    import atexit
```

Load dependencies: `atexit`. Within `configure_telemetry`.

### Line 37

```text

```

Separate logical steps without changing execution.

### Line 38

```text
    from opentelemetry.exporter.otlp.proto.http.metric_exporter import OTLPMetricExporter
```

Import `OTLPMetricExporter` from `opentelemetry.exporter.otlp.proto.http.metric_exporter`. Within `configure_telemetry`.

### Line 39

```text
    from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
```

Import `OTLPSpanExporter` from `opentelemetry.exporter.otlp.proto.http.trace_exporter`. Within `configure_telemetry`.

### Line 40

```text
    from opentelemetry.sdk.metrics import MeterProvider
```

Import `MeterProvider` from `opentelemetry.sdk.metrics`. Within `configure_telemetry`.

### Line 41

```text
    from opentelemetry.sdk.metrics.export import PeriodicExportingMetricReader
```

Import `PeriodicExportingMetricReader` from `opentelemetry.sdk.metrics.export`. Within `configure_telemetry`.

### Line 42

```text
    from opentelemetry.sdk.resources import Resource
```

Import `Resource` from `opentelemetry.sdk.resources`. Within `configure_telemetry`.

### Line 43

```text
    from opentelemetry.sdk.trace import TracerProvider
```

Import `TracerProvider` from `opentelemetry.sdk.trace`. Within `configure_telemetry`.

### Line 44

```text
    from opentelemetry.sdk.trace.export import BatchSpanProcessor
```

Import `BatchSpanProcessor` from `opentelemetry.sdk.trace.export`. Within `configure_telemetry`.

### Line 45

```text

```

Separate logical steps without changing execution.

### Line 46

```text
    resource = Resource.create({"service.name": "ai-integration-fabric"})
```

Set `resource` from `Resource.create({"service.name": "ai-integration-fabric"})`. Within `configure_telemetry`.

### Line 47

```text
    provider = TracerProvider(resource=resource)
```

Set `provider` from `TracerProvider(resource=resource)`. Within `configure_telemetry`.

### Line 48

```text
    provider.add_span_processor(
```

Evaluate `provider.add_span_processor(         BatchSpanProcessor(             OTLPSpanExporter(endpoint=endpoint.rstrip("/") + "/v1/traces", timeout=5)         )     )` for its documented operation or side effect. Within `configure_telemetry`.

### Line 49

```text
        BatchSpanProcessor(
```

Evaluate `provider.add_span_processor(         BatchSpanProcessor(             OTLPSpanExporter(endpoint=endpoint.rstrip("/") + "/v1/traces", timeout=5)         )     )` for its documented operation or side effect. Within `configure_telemetry`.

### Line 50

```text
            OTLPSpanExporter(endpoint=endpoint.rstrip("/") + "/v1/traces", timeout=5)
```

Evaluate `provider.add_span_processor(         BatchSpanProcessor(             OTLPSpanExporter(endpoint=endpoint.rstrip("/") + "/v1/traces", timeout=5)         )     )` for its documented operation or side effect. Within `configure_telemetry`.

### Line 51

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `configure_telemetry`.

### Line 52

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `configure_telemetry`.

### Line 53

```text
    reader = PeriodicExportingMetricReader(
```

Set `reader` from `PeriodicExportingMetricReader(         OTLPMetricExporter(endpoint=endpoint.rstrip("/") + "/v1/metrics", timeout=5),         export_interval_millis=5000,     )`. Within `configure_telemetry`.

### Line 54

```text
        OTLPMetricExporter(endpoint=endpoint.rstrip("/") + "/v1/metrics", timeout=5),
```

Set `reader` from `PeriodicExportingMetricReader(         OTLPMetricExporter(endpoint=endpoint.rstrip("/") + "/v1/metrics", timeout=5),         export_interval_millis=5000,     )`. Within `configure_telemetry`.

### Line 55

```text
        export_interval_millis=5000,
```

Set `reader` from `PeriodicExportingMetricReader(         OTLPMetricExporter(endpoint=endpoint.rstrip("/") + "/v1/metrics", timeout=5),         export_interval_millis=5000,     )`. Within `configure_telemetry`.

### Line 56

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `configure_telemetry`.

### Line 57

```text
    meter_provider = MeterProvider(resource=resource, metric_readers=[reader])
```

Set `meter_provider` from `MeterProvider(resource=resource, metric_readers=&#91;reader&#93;)`. Within `configure_telemetry`.

### Line 58

```text
    trace.set_tracer_provider(provider)
```

Evaluate `trace.set_tracer_provider(provider)` for its documented operation or side effect. Within `configure_telemetry`.

### Line 59

```text
    metrics.set_meter_provider(meter_provider)
```

Evaluate `metrics.set_meter_provider(meter_provider)` for its documented operation or side effect. Within `configure_telemetry`.

### Line 60

```text
    atexit.register(provider.shutdown)
```

Evaluate `atexit.register(provider.shutdown)` for its documented operation or side effect. Within `configure_telemetry`.

### Line 61

```text
    atexit.register(meter_provider.shutdown)
```

Evaluate `atexit.register(meter_provider.shutdown)` for its documented operation or side effect. Within `configure_telemetry`.
