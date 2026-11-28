# ADR 0002: A local, vendor-neutral SDK with explicit optional integrations

Status: accepted following the user's implementation choices.

## Context and decision

Use AI Integration Fabric as the product name and `ai_fabric` as the package. Retain the selected database/driver as actual technical dependencies and retain the user-provided repository address. Do not obscure the real stack by renaming upstream imports or protocol settings.

Implement all R01–R11 using SDK, CLI, and typed HTTP interactions. Do not add a browser dashboard. Keep AI framework, tabular, model, streaming, HTTP and exporter dependencies in explicit optional groups where possible. Use local services, CPU embeddings and project-authored/synthetic data; no paid provider is required.

Default RAG responses are cited extracts so the first demonstration remains inspectable and reproducible. Optional local Ollama generation preserves sources and reports its mode; it cannot silently replace extract mode or call a remote provider. Pin the embedding model identity and separate real model evaluation from deterministic vector tests.

## Consequences

The project demonstrates integration behavior without introducing a custom database, wire protocol, mandatory cloud account, GPU, general-purpose agent swarm, or production deployment claim. Full later-roadmap integrations such as Feast, Spark/Flink, dbt, BI and additional orchestration platforms remain future work.

The local prototype's identity, network and storage defaults need independent review before multi-user production hosting. Passing synthetic acceptance tests demonstrates those scenarios, not universal correctness. Separate executed outcomes from plans and unverified capabilities in the verification record.
