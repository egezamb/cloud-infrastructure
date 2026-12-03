# Pod disruption budget review

> Reference procedure; not a record of a production drill.

## When to use

A drain or rollout waits because a disruption budget allows no eviction.

## Procedure

Compare `minAvailable` or `maxUnavailable` with the current number of ready replicas. A budget that equals the replica count blocks every voluntary eviction. A single-replica workload cannot have both a budget and a drain without downtime.

## Evidence

Record the budget, the ready replica count and the operation that was blocked.

## Stop and recovery criteria

Do not delete the budget during an incident without the workload owner's agreement.

## Reference

[Primary documentation](https://kubernetes.io/docs/tasks/run-application/configure-pdb/)

[All procedures](README.md)
