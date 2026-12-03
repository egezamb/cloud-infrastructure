# Container memory limits

> Reference procedure; not a record of a production drill.

## When to use

A container is terminated with reason OOMKilled.

## Procedure

Compare the container's working set over time with its memory limit. Check whether usage grows steadily, which suggests a leak, or spikes with load. Set the request near steady usage and the limit with headroom for the measured peak.

## Evidence

Record usage percentiles, the request and limit, and the load at the time of each kill.

## Stop and recovery criteria

Raising the limit without knowing the growth pattern only delays the next kill.

## Reference

[Primary documentation](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/)

[All procedures](README.md)
