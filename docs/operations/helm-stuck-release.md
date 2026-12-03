# Stuck Helm release

> Reference procedure; not a record of a production drill.

## When to use

A release is left in pending-install, pending-upgrade or failed state.

## Procedure

Read `helm history` to find the last deployed revision. Check that no other upgrade is still running before acting. Roll back to the last deployed revision with `helm rollback`, then find out why the upgrade failed before retrying it.

## Evidence

Record the revision history, the failed revision's status message and the resources that did not become ready.

## Stop and recovery criteria

Do not delete Helm's release secrets to clear the state; that loses the history the rollback needs.

## Reference

[Primary documentation](https://helm.sh/docs/helm/helm_rollback/)

[All procedures](README.md)
