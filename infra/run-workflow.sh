#!/bin/sh
# Public synthetic workflow only; never put private execution payloads in CI logs.
set -eu
n8n import:workflow --input=/workflows/demo.json
n8n execute --id=fabric-demo --rawOutput
