# Architectural decisions

## Shared root rather than copied environments
A single module contract reduces configuration drift and permits the same code revision to be promoted. Separate state keys isolate environments; separate subscriptions and identities provide stronger isolation and are recommended for production. A shared root does not imply shared state.

## Declarative provisioning rather than imperative scripts
Terraform calculates changes from desired configuration and state. The generator validates inputs but does not create resources. Repeated generation is deterministic; actual infrastructure idempotency must be established by an authenticated second plan after deployment.

## Deny by default
The workload subnet denies inbound traffic and disables default outbound access. Storage disables public access and shared keys. Application connectivity and private endpoints are consumer-specific extensions. LRS is selected for a minimal example, not a production durability recommendation.

## Plan-only demonstration
An apply pipeline requires immutable reviewed plans, environment approvals, state protection and a separately authorised identity. This reference deliberately stops at plan inspection to avoid accidental cloud expenditure.
