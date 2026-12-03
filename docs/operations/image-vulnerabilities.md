# Image vulnerability triage

> Reference procedure; not a record of a production drill.

## When to use

An image scan reports new vulnerabilities.

## Procedure

Separate findings in the base image from those in application dependencies. Check whether a fixed version exists and whether the vulnerable code is reachable in this service. Rebuild on an updated base image rather than patching a running container.

## Evidence

Record the finding ID, package, fixed version and the decision with its reason.

## Stop and recovery criteria

Document an accepted risk with an expiry date instead of a permanent ignore rule.

## Reference

[Primary documentation](https://trivy.dev/latest/docs/scanner/vulnerability/)

[All procedures](README.md)
