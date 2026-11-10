# DNS cutover checks

> Reference procedure; not a record of a production drill.

## When to use

Traffic needs to move to a replacement endpoint.

## Procedure

Verify the new endpoint with the intended Host header and TLS server name before changing DNS. Inventory A, AAAA and CNAME records and their current TTLs. Lower TTL ahead of the planned move if appropriate; existing cached responses keep their original expiry.

## Evidence

Record old and new targets, authoritative answers, observed resolver answers and application health. Keep both endpoints capable of safe operation throughout the cache window.

## Stop and recovery criteria

Do not run independent database writers on old and new hosts. Reverting DNS is not instantaneous; preserve the previous endpoint until the observed cache window has passed.

## Reference

[Primary documentation](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resource-record-sets-values-basic.html)

[All procedures](README.md)
