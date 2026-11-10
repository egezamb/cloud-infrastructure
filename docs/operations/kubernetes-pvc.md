# PVC recovery checks

> Reference procedure; not a record of a production drill.

## When to use

A stateful workload cannot mount or reuse its volume.

## Procedure

Inspect PVC/PV status, StorageClass, access mode, topology and events. Determine whether the claim is waiting for a consumer or whether provisioning failed. Examine the storage driver and node mount errors separately from application filesystem permissions.

## Evidence

Record claim identity and reclaim policy before changes. In a drill, write a known marker and verify it after rescheduling; a Bound claim or Ready Pod alone does not establish data integrity.

## Stop and recovery criteria

Do not delete a claim to fix mounting without understanding the reclaim policy and backup state. Resume writers only after the intended existing volume is mounted.

## Reference

[Primary documentation](https://kubernetes.io/docs/concepts/storage/persistent-volumes/)

[All procedures](README.md)
