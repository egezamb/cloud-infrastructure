# Provider version upgrade

> Reference procedure; not a record of a production drill.

## When to use

A Terraform provider needs a new major or minor version.

## Procedure

Read the provider's upgrade guide for the target version. Update the version constraint, run `terraform init -upgrade` and commit the changed dependency lock file. Review the plan for replaced resources before any apply.

## Evidence

Record the old and new versions, the lock file change and the plan summary.

## Stop and recovery criteria

Stop if the plan replaces a stateful resource; handle that change on its own.

## Reference

[Primary documentation](https://developer.hashicorp.com/terraform/language/files/dependency-lock)

[All procedures](README.md)
