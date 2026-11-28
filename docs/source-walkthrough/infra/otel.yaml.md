# `infra/otel.yaml`

Generated; edit the source or generator, then regenerate.

Purpose: the behavior defined by this source file.

SHA-256: `15d63997d14da4b51dc4c1693429416687d194577261050425e4de6b8d6ccfee` · 16 source lines.

[Source](../../../infra/otel.yaml) · [Walkthrough index](../index.md)

### Line 1

```text
receivers:
```

Begin the `receivers` configuration group.

### Line 2

```text
  otlp:
```

Begin the `otlp` configuration group.

### Line 3

```text
    protocols:
```

Begin the `protocols` configuration group.

### Line 4

```text
      http:
```

Begin the `http` configuration group.

### Line 5

```text
        endpoint: 0.0.0.0:4318
```

Set `endpoint` to `0.0.0.0:4318` in `http`.

### Line 6

```text
exporters:
```

Begin the `exporters` configuration group.

### Line 7

```text
  debug:
```

Begin the `debug` configuration group.

### Line 8

```text
    verbosity: basic
```

Set `verbosity` to `basic` in `debug`.

### Line 9

```text
service:
```

Begin the `service` configuration group.

### Line 10

```text
  pipelines:
```

Begin the `pipelines` configuration group.

### Line 11

```text
    traces:
```

Begin the `traces` configuration group.

### Line 12

```text
      receivers: [otlp]
```

Set `receivers` to `&#91;otlp&#93;` in `traces`.

### Line 13

```text
      exporters: [debug]
```

Set `exporters` to `&#91;debug&#93;` in `traces`.

### Line 14

```text
    metrics:
```

Begin the `metrics` configuration group.

### Line 15

```text
      receivers: [otlp]
```

Set `receivers` to `&#91;otlp&#93;` in `metrics`.

### Line 16

```text
      exporters: [debug]
```

Set `exporters` to `&#91;debug&#93;` in `metrics`.
