# Credential rotation coordination

> Reference procedure; not a record of a production drill.

## When to use

A database or service credential must change.

## Procedure

Inventory all readers, including workers and scheduled jobs. Determine whether the backend supports overlapping credentials. Updating a Kubernetes Secret does not necessarily rotate the database account or refresh an existing process environment. Plan backend and client changes together.

## Evidence

Test new credentials with a non-sensitive operation, then verify each consumer has adopted them. Record key identifiers or versions, never credential values. Test revocation of the old credential after the overlap window.

## Stop and recovery criteria

Do not revoke the old credential until all intended readers are confirmed. If adoption fails, keep the overlap or use the documented rollback path; do not silently create a new unrelated database.

## Reference

[Primary documentation](https://kubernetes.io/docs/concepts/configuration/secret/)

[All procedures](README.md)
