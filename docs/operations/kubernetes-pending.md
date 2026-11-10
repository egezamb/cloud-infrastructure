# Pending Pod diagnosis

> Reference procedure; not a record of a production drill.

## When to use

A new Pod cannot be scheduled or initialized.

## Procedure

Read Pod events first. Distinguish unschedulable resource requests, taints, affinity conflicts and unbound claims from image-pull or container-configuration failures. Compare requested resources with node allocatable capacity; low current CPU usage does not imply a Pod fits.

## Evidence

Record scheduling reasons, claim status and node constraints. Inspect the workload controller so a temporary Pod edit is not mistaken for a durable fix.

## Stop and recovery criteria

Do not remove all taints or reduce resource requests blindly. Validate the intended placement and wait for application readiness after the specific constraint is corrected.

## Reference

[Primary documentation](https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/)

[All procedures](README.md)
