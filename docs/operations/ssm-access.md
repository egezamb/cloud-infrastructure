# SSM parameter access diagnosis

> Reference procedure; not a record of a production drill.

## When to use

An application cannot retrieve its configuration at startup.

## Procedure

Confirm the workload identity, region and parameter path. Distinguish a missing parameter from access denied. For SecureString with a customer-managed key, examine both the identity policy and KMS key policy. Check endpoint reachability separately from authorization.

## Evidence

Capture request IDs and error classes, not decrypted parameter values. Review the exact parameter ARN and key scope privately; avoid widening permissions to all parameters to make a test pass.

## Stop and recovery criteria

Keep startup failed rather than substituting an empty credential. Recovery means the intended identity retrieves only the required configuration and the application authenticates successfully.

## Reference

[Primary documentation](https://docs.aws.amazon.com/systems-manager/latest/userguide/sysman-paramstore-access.html)

[All procedures](README.md)
