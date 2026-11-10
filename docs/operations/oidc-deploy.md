# OIDC deployment identity review

> Reference procedure; not a record of a production drill.

## When to use

A workflow obtains temporary cloud credentials.

## Procedure

Restrict the trust policy to the expected audience and repository subject, including the chosen branch or environment. Give id-token write permission only to the job that needs it. Keep cloud authorization narrowly scoped independently of the OIDC trust decision.

## Evidence

Review the generated subject for the actual trigger and environment. Test an authorized deployment and a disallowed branch in a non-production account. Record denied requests without publishing tokens.

## Stop and recovery criteria

Do not replace a failing subject restriction with a wildcard for every repository. Recovery requires the intended workflow to authenticate while unrelated workflows remain denied.

## Reference

[Primary documentation](https://docs.github.com/en/actions/how-tos/secure-your-work/security-harden-deployments/oidc-in-aws)

[All procedures](README.md)
