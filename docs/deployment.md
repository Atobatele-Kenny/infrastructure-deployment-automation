# Deployment and promotion

Pull requests run offline configuration and Terraform checks. Promote the same reviewed commit from dev to prod, not the dev state or generated inputs. Configure GitHub environments dev and prod with branch restrictions and required reviewers where supported. Use distinct Azure identities with federated subjects repo:OWNER/REPO:environment:dev and repo:OWNER/REPO:environment:prod, audience api://AzureADTokenExchange. Grant only the permissions required for reading the target and locking state. Provider registration may require separate bootstrap.

The manual workflow selects an environment, renders its configuration, initialises its remote backend, creates a plan and inspects selected security properties. State keys are derived from the environment. Configure environment variables AZURE_CLIENT_ID, AZURE_TENANT_ID, AZURE_SUBSCRIPTION_ID, STATE_ACCOUNT and STATE_CONTAINER. Use separate state containers or accounts for stronger access isolation. Hosted runners need network access to the backend.

No apply or plan artifact upload is included. For a real apply process, use a separately authorised identity, exact reviewed plan, protected environment and state-scoped concurrency. Re-plan after drift or approval expiry. A successful plan check is not a comprehensive compliance assessment.
