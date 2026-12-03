# CrashLoopBackOff diagnosis

> Reference procedure; not a record of a production drill.

## When to use

A container restarts repeatedly and the Pod shows CrashLoopBackOff.

## Procedure

Read `kubectl logs --previous` for the last failed run and the container's last state in `kubectl describe pod`. Distinguish an application exit, an OOM kill and a failed liveness probe. Compare environment, configuration and image with the last working revision.

## Evidence

Record the exit code, termination reason, restart count and the first error in the previous log.

## Stop and recovery criteria

Do not remove the liveness probe to stop the restarts; fix the probe or the cause.

## Reference

[Primary documentation](https://kubernetes.io/docs/tasks/debug/debug-application/debug-pods/)

[All procedures](README.md)
