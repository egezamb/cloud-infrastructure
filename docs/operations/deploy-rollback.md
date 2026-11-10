# Application rollback decision

> Reference procedure; not a record of a production drill.

## When to use

A new application revision breaks a user workflow.

## Procedure

Pause further deployment and identify the previous artifact digest. Check whether migrations or new writes changed the schema or data format. Separate reversible application changes from irreversible data transformations. Run the previous artifact against a representative restored database when compatibility is uncertain.

## Evidence

Record failing and candidate revisions, migration state and the user-level smoke test. Keep logs from the failed revision before replacing its containers.

## Stop and recovery criteria

Do not assume an old image can read a new schema. If rollback is unsafe, use a targeted forward fix or an explicitly approved recovery plan. Verify login and a representative read/write after mitigation.

## Reference

[Primary documentation](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/)

[All procedures](README.md)
