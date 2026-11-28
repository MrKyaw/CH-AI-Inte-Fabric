"""Payload-free OpenTelemetry instrumentation, inert without a configured provider."""

from collections.abc import Iterator
from contextlib import contextmanager
from time import monotonic

from opentelemetry import metrics, trace
from opentelemetry.trace import Status, StatusCode

tracer = trace.get_tracer("ai_fabric")
meter = metrics.get_meter("ai_fabric")
duration = meter.create_histogram("fabric.operation.duration", unit="s")
failures = meter.create_counter("fabric.operation.failures")
batch_rows = meter.create_histogram("fabric.insert.rows", unit="{row}")


@contextmanager
def operation(name: str) -> Iterator[None]:
    start = monotonic()
    attributes = {"fabric.operation": name}
    with tracer.start_as_current_span(
        name, attributes=attributes, record_exception=False, set_status_on_exception=False
    ) as span:
        try:
            yield
        except BaseException:
            failures.add(1, attributes)
            span.set_status(Status(StatusCode.ERROR))
            raise
        finally:
            duration.record(monotonic() - start, attributes)


def configure_telemetry(endpoint: str) -> None:
    """Opt-in OTLP export; endpoint configuration belongs to the application owner."""
    import atexit

    from opentelemetry.exporter.otlp.proto.http.metric_exporter import OTLPMetricExporter
    from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
    from opentelemetry.sdk.metrics import MeterProvider
    from opentelemetry.sdk.metrics.export import PeriodicExportingMetricReader
    from opentelemetry.sdk.resources import Resource
    from opentelemetry.sdk.trace import TracerProvider
    from opentelemetry.sdk.trace.export import BatchSpanProcessor

    resource = Resource.create({"service.name": "ai-integration-fabric"})
    provider = TracerProvider(resource=resource)
    provider.add_span_processor(
        BatchSpanProcessor(
            OTLPSpanExporter(endpoint=endpoint.rstrip("/") + "/v1/traces", timeout=5)
        )
    )
    reader = PeriodicExportingMetricReader(
        OTLPMetricExporter(endpoint=endpoint.rstrip("/") + "/v1/metrics", timeout=5),
        export_interval_millis=5000,
    )
    meter_provider = MeterProvider(resource=resource, metric_readers=[reader])
    trace.set_tracer_provider(provider)
    metrics.set_meter_provider(meter_provider)
    atexit.register(provider.shutdown)
    atexit.register(meter_provider.shutdown)
