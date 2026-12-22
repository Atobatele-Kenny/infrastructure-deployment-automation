# Infrastructure Deployment Automation

I designed this reference to demonstrate how a platform team can deliver consistent Azure environments without copying Terraform roots or relying on manual portal changes. Environment configuration is treated as an input contract; reusable modules define the infrastructure, and deployment controls govern changes.

## Architecture

```mermaid
flowchart LR
 C[Versioned environment JSON] --> V[Configuration validation]
 V --> G[Deterministic Terraform inputs]
 G --> T[Shared Terraform root]
 T --> P[Plan and safety checks]
 P --> R[Human review]
 R -. external apply process .-> A[Azure environment]
```

The synthetic dev and production environments use separate address spaces and state keys. Production is not a copy of dev state: it is an independent deployment of the same module contract. The reference provisions a resource group, VNet, subnet, NSG and hardened storage account. Private storage access requires an endpoint or other approved connectivity added by the consumer; no data-plane access is assumed.

## Repository guide

- [Configuration contract](docs/configuration.md)
- [Deployment and promotion](docs/deployment.md)
- [State, drift and recovery](docs/operations.md)
- [Architecture decisions](docs/decisions.md)
- [Terraform root](terraform/main.tf)
- [Environment generator](automation/configure.py)
- [Plan safety checks](automation/guard.py)

## Offline demonstration

```bash
python3 -m unittest discover -s tests -v
python3 -m automation.configure environments/dev.json --output terraform/generated.tfvars.json
terraform -chdir=terraform init -backend=false
terraform -chdir=terraform validate
terraform fmt -recursive -check
```

The generated inputs contain no credentials. Subscription ID is supplied separately for authenticated planning. The manual plan workflow uses OIDC and externally bootstrapped remote state; it never applies changes. No live deployment or drift measurement has been performed. All examples are synthetic and independent of customer environments.
