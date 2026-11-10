# Incident triage

> Reference procedure; not a record of a production drill.

## When to use

An alert or user report indicates the service is unavailable.

## Procedure

Record the first observed failure time in UTC, affected route, response code and current deployment revision. Compare external symptoms with local service health. Check recent deploys and configuration changes before changing anything. Assign an incident owner and a separate person for communication when available.

## Evidence

Capture a redacted request ID, deployment revision and timeline. Do not paste cookies, authorization headers or complete environment dumps into an incident ticket.

## Stop and recovery criteria

Stop speculative changes if the fault domain is still unknown. Recovery requires a successful user-level request and stable error rate over an agreed observation window.

## Reference

[Primary documentation](https://sre.google/workbook/incident-response/)

[All procedures](README.md)
