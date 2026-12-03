# Node drain for maintenance

> Reference procedure; not a record of a production drill.

## When to use

A node must be emptied before an upgrade or replacement.

## Procedure

Cordon the node first, then drain it with `kubectl drain --ignore-daemonsets`. Check that other nodes have capacity for the evicted Pods and that each workload has enough replicas to keep serving. Watch for Pods using local storage, which are lost with the node.

## Evidence

Record the node, the Pods evicted, where they were rescheduled and the time each became ready.

## Stop and recovery criteria

Stop if a drain waits on a Pod disruption budget; resolve it rather than forcing deletion.

## Reference

[Primary documentation](https://kubernetes.io/docs/tasks/administer-cluster/safely-drain-node/)

[All procedures](README.md)
