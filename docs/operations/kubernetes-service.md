# Service without endpoints

> Reference procedure; not a record of a production drill.

## When to use

Requests to a Service fail although its Pods are running.

## Procedure

Compare the Service selector with the Pod labels and check the EndpointSlices for ready addresses. Confirm `targetPort` matches the port the container listens on. A Pod that is running but not ready is not an endpoint.

## Evidence

Record the selector, the Pod labels, the EndpointSlice addresses and the readiness state.

## Stop and recovery criteria

Do not bypass the Service with a Pod IP; it changes on every restart.

## Reference

[Primary documentation](https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/)

[All procedures](README.md)
