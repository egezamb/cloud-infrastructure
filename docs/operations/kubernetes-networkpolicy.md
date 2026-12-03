# Network policy change review

> Reference procedure; not a record of a production drill.

## When to use

A new or changed NetworkPolicy is about to apply to a namespace.

## Procedure

List the policies that select the affected Pods; once one selects a Pod for a direction, only allowed traffic passes in that direction. Include DNS egress to the cluster resolver when restricting egress. Confirm the cluster's network plugin enforces policies at all.

## Evidence

Record the selected Pods, the allowed peers and ports, and a connectivity test from an allowed and a denied peer.

## Stop and recovery criteria

Roll back the policy if a required flow breaks; do not add a broad allow rule as a fix.

## Reference

[Primary documentation](https://kubernetes.io/docs/concepts/services-networking/network-policies/)

[All procedures](README.md)
