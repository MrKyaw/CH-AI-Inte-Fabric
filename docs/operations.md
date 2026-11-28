# Local operations and troubleshooting

Operate this prototype against isolated local containers and synthetic data. Production deployment, cloud provisioning, package publication, and public service exposure are separate decisions.

## Start and health

```sh
docker compose -f infra/compose.yaml up -d --wait
docker compose -f infra/compose.yaml ps
uv run fabric init
```

Compose health is a prerequisite. The HTTP `/health` endpoint checks the process; `/ready` checks whether its database dependency is usable. Neither proves that embedding downloads, Kafka replay, n8n, or tenant policy tests passed.

Configuration is supplied with `FABRIC_` environment fields described in the [API guide](api.md). Never publish `docker inspect`, environment dumps, or verbose credential-bearing command output. Use service-specific bounded logs and redact them before sharing.

## Diagnose common failures

| Symptom | Check | Action |
|---|---|---|
| Docker daemon permission/connection error | Engine running and host sandbox/socket access | Resolve engine/access; do not substitute mocked integration results |
| Database connection fails | Compose health, loopback port, host/database, runtime credentials | Correct local configuration; distinguish unavailable database from malformed query |
| Missing database at startup | Explicit initialization and selected database | Run schema setup against the isolated development target only |
| Search returns no rows | Tenant, model revision, dimension, metadata predicate, ingestion acknowledgement | Inspect non-sensitive identity/version fields and known fixture data |
| Vector rejected | Finite nonzero values, exact dimension/model identity | Re-embed with the declared model; do not pad/truncate silently |
| Feature unexpectedly missing | Entity/name and both time cutoffs | Check when information became available, not just when it occurred |
| Feature stale | Event age relative to requested cutoff and freshness threshold | Surface stale state explicitly; do not substitute zero |
| API unauthorized/forbidden | Runtime token mapping and server tenant assignment | Supply an authorized runtime credential; do not trust caller tenant input |
| API request body returns 413 | Actual JSON/body size, including chunked input | Split the input into smaller batches within the 4 MiB request boundary |
| API returns capacity503 | Per-app `max_concurrency` operation slots | Reduce concurrent calls; initialization/cleanup owns its slot until completed |
| Saturation | Pending/active bounds and workload duration | Reduce submissions or add bounded backpressure; avoid tight retry loops |
| Ambiguous write | Operation ID, earlier acknowledgements, stable record identity | Reconcile stored logical records before replaying |
| Model unavailable | Optional extra, download permission, model cache and revision | Configure/download the declared local model; never silently call a paid provider |
| n8n cannot reach API | Container network versus host loopback | Use the documented host gateway/service address and configured API bind policy |
| Kafka repeats data | Offset commit timing and event IDs | Preserve stable IDs/version; expect at-least-once delivery |
| Docs check fails | Changed source hash, missing walkthrough, broken relative destination | Regenerate using the source tool and fix links; do not hand-edit generated pages |

## Observe without recording payloads

Use operation names, status, durations, batch counts and operation identifiers for diagnosis. Logs/metrics/traces must omit credentials, SQL strings, bound values, document text, embeddings, prompts and answers. Configure optional exporters through their documented endpoints; inspect captured data in tests to verify redaction rather than assuming SDK defaults suffice.

The [technology guide](technology.md#telemetry-setup) describes the opt-in CLI/SDK exporter and local collector endpoint. The default server profile also [bounds resources and disables selected database logs](technology.md#local-resource-and-diagnostics-profile). Account for reduced diagnostic history when troubleshooting; do not re-enable payload-bearing logs or relax memory/thread limits solely to conceal a failing test.

Performance problems should be reproduced with declared fixtures. Inspect database query plans and scoped query logs locally only, with attention to sensitive SQL/payload content. Keep such raw runtime captures out of the public repository.

## Stop and reset

```sh
docker compose -f infra/compose.yaml down
```

This stops the local stack without deliberately removing declared persistent volumes. Volume removal, schema dropping, and credential changes are explicit destructive operations; check target ownership and preserve any needed evidence first. A normal test retry should not silently reset unrelated services or delete user data.

Close SDK resources through context managers. Stop submitting async work before shutdown, then allow owned work to drain before closing its transport. Cancellation may stop waiting without stopping the underlying request; account for that when deciding whether to replay a write.

## Upgrade and rollback

Pin the distribution, lockfile, server image, and model revision together for reproducibility. Test dependency changes in isolation with the full contract/integration suite. Upgrade documentation and examples with any interface change.

For this initial prototype, rollback means returning to a previously verified code/image/lockfile combination and rerunning the acceptance suite against isolated data. The project does not promise automatic database downgrades, production migration rollback, backup/restore readiness, or release support policy.
