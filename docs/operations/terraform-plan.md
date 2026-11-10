# Terraform plan review

> Reference procedure; not a record of a production drill.

## When to use

An infrastructure change is ready for review.

## Procedure

Confirm account, region, workspace and backend before planning. Review replacements, deletions, IAM scope, network exposure and persistent-storage lifecycle. Save a plan only in access-controlled storage; it can contain secret values even when terminal output is redacted.

## Evidence

Record source revision, Terraform/provider versions and a redacted change summary. Review the exact plan intended for apply and produce a new plan when state or configuration changes.

## Stop and recovery criteria

Stop if a data resource is unexpectedly replaced or the target account differs. Do not treat a clean syntax check as evidence that a destructive plan is safe.

## Reference

[Primary documentation](https://developer.hashicorp.com/terraform/cli/commands/plan)

[All procedures](README.md)
