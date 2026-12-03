# Leaked credential response

> Reference procedure; not a record of a production drill.

## When to use

A credential appears in a commit, log, ticket or chat.

## Procedure

Revoke or rotate the credential first; removing it from history does not make it secret again. Check the provider's access logs for use after the leak. Then remove it from the source and add a scanning rule so it is caught next time.

## Evidence

Record the credential type, where it appeared, when it was revoked and any use found.

## Stop and recovery criteria

Treat the credential as compromised from the moment it was pushed, even to a private repository.

## Reference

[Primary documentation](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning)

[All procedures](README.md)
