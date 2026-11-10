# Probe design review

> Reference procedure; not a record of a production drill.

## When to use

Restarts increase during dependency slowness or startup.

## Procedure

Separate startup allowance, readiness to receive traffic and liveness of the process. A slow external database should not automatically cause every application process to restart. Measure real startup time and failure behavior before selecting thresholds.

## Evidence

In staging, delay startup and interrupt a dependency independently. Observe readiness transitions, restart counts and request failures. Check that the probe endpoint is cheap and does not expose sensitive state.

## Stop and recovery criteria

Avoid simply extending every timeout. Recovery means the workload stops receiving unsuitable traffic without entering a restart loop during a transient dependency outage.

## Reference

[Primary documentation](https://kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/)

[All procedures](README.md)
