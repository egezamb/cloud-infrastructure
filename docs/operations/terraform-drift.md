# Terraform drift detection

> Reference procedure; not a record of a production drill.

## When to use

Infrastructure may have been changed outside Terraform.

## Procedure

Run `terraform plan -refresh-only` to see what changed in the real resources without proposing changes. Decide per change whether to adopt it into the configuration or revert it with a normal apply. Find who made the change from CloudTrail before reverting.

## Evidence

Record the drifted attributes, the CloudTrail event and the decision taken for each.

## Stop and recovery criteria

Do not apply a refresh-only plan that would record a manual security change as the desired state.

## Reference

[Primary documentation](https://developer.hashicorp.com/terraform/tutorials/state/resource-drift)

[All procedures](README.md)
