# TLS renewal failure

> Reference procedure; not a record of a production drill.

## When to use

The certificate approaches expiry or HTTPS negotiation fails.

## Procedure

Check authoritative DNS, public A and AAAA records, system time and Caddy logs. Identify the challenge type actually used. Verify the required public challenge route reaches the intended host. Check persistent Caddy storage and permissions; replacing the certificate store can cause unnecessary issuance attempts.

## Evidence

Record expiry, issuer, affected hostname and sanitized ACME error. Test HTTPS from outside the host as well as locally so DNS and firewall problems are visible.

## Stop and recovery criteria

Avoid repeated production issuance attempts while diagnosis is incomplete. Use the ACME staging service for experiments and verify the final publicly served certificate after recovery.

## Reference

[Primary documentation](https://caddyserver.com/docs/automatic-https)

[All procedures](README.md)
