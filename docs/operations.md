# State, drift and recovery

Bootstrap a dedicated Azure Storage backend separately with Entra authentication, restricted access, versioning and recovery controls. State may contain sensitive data. Never commit it or upload unrestricted plan JSON. Use the backend lease for locking and investigate the owning process before any force-unlock.

Run a scheduled or manually approved authenticated terraform plan -detailed-exitcode against the intended environment: 0 means no changes, 1 error, 2 changes proposed. A normal plan includes configuration changes as well as drift; compare against the deployed revision before attributing a difference to drift. Do not auto-apply remediation. Investigate portal changes, policy remediation and provider changes, then decide whether to revert or adopt them.

For a failed deployment, inspect the actual resources and state, correct the cause and re-plan. Do not restore an old state merely to undo infrastructure changes. For state loss, recover a known version under an exclusive maintenance window and reconcile against actual resources. For a configuration rollback, revert the reviewed commit and inspect the new plan for destructive changes. Data recovery is a separate procedure.
