# Terraform state lock contention

> Reference procedure; not a record of a production drill.

## When to use

A plan or apply cannot obtain the state lock.

## Procedure

Identify the lock owner and active CI run before intervening. Check whether an apply is still progressing or has lost its terminal. Coordinate one writer per state. A slow operation is not evidence that the lock is stale.

## Evidence

Record lock metadata, the relevant job and the confirmed process state. Preserve an accessible state version before an exceptional recovery operation.

## Stop and recovery criteria

Do not disable locking as a routine workaround. Force-unlock only after proving no writer remains and following the backend-specific recovery procedure; then inspect a fresh plan.

## Reference

[Primary documentation](https://developer.hashicorp.com/terraform/language/state/locking)

[All procedures](README.md)
