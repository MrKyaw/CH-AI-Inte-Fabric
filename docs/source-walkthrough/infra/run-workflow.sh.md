# `infra/run-workflow.sh`

Generated; edit the source or generator, then regenerate.

Purpose: the behavior defined by this source file.

SHA-256: `b5dfd37fc9f9f70c7be521f299905a1da119af4061459d3c8f2bc5aa59a0d172` · 5 source lines.

[Source](../../../infra/run-workflow.sh) · [Walkthrough index](../index.md)

### Line 1

```text
#!/bin/sh
```

Document configuration intent: !/bin/sh

### Line 2

```text
# Public synthetic workflow only; never put private execution payloads in CI logs.
```

Document configuration intent: Public synthetic workflow only; never put private execution payloads in CI logs.

### Line 3

```text
set -eu
```

Run workflow step `set -eu`; failures remain visible to the caller.

### Line 4

```text
n8n import:workflow --input=/workflows/demo.json
```

Run workflow step `n8n import:workflow --input=/workflows/demo.json`; failures remain visible to the caller.

### Line 5

```text
n8n execute --id=fabric-demo --rawOutput
```

Run workflow step `n8n execute --id=fabric-demo --rawOutput`; failures remain visible to the caller.
