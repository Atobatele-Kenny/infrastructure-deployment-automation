# Environment contract

Each JSON record declares environment, naming prefix, approved region, network and subnet, globally unique storage name, accountable owner and blob retention. The generator rejects unknown fields, invalid CIDRs, out-of-network subnets and production retention below 30 days. Pair validation rejects overlapping environment networks and duplicate storage names. Global Azure name availability and overlap with networks outside these examples require separate checks.

Generated inputs are deterministic and ignored by Git. Never edit them as the source of truth. Change the JSON, review the diff, regenerate and plan. The Terraform root assumes the generator has been used; direct Terraform callers can bypass its checks. Terraform resource references establish dependency order: resource group before modules, VNet before subnet, subnet and NSG before association. No custom scheduler is needed.
