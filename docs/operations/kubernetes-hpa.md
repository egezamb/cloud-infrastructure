# Autoscaler not scaling

> Reference procedure; not a record of a production drill.

## When to use

Load rises but the HorizontalPodAutoscaler does not add replicas.

## Procedure

Read the conditions in `kubectl describe hpa`. Missing CPU requests or an unavailable metrics server leave the target unknown. Check whether the maximum replica count is already reached and whether new Pods are pending for lack of capacity.

## Evidence

Record the current and target metric, the replica bounds and the autoscaler's conditions.

## Stop and recovery criteria

Scaling replicas by hand while an autoscaler owns the workload is overwritten on the next sync.

## Reference

[Primary documentation](https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/)

[All procedures](README.md)
