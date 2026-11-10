# Helm upgrade preflight

> Reference procedure; not a record of a production drill.

## When to use

A chart revision is about to replace a running release.

## Procedure

Record release revision, chart version, supplied values and image digests. Render the candidate and examine selectors, PVC templates, hooks and Secret handling. Treat exported values and rendered manifests as sensitive. Exercise the same version transition in a disposable environment.

## Evidence

Compare unchanged-value upgrades with meaningful configuration changes. Check retained credentials, application readiness and a real request after upgrade. Keep evidence for both old and new revisions.

## Stop and recovery criteria

Stop on unexpected immutable-field changes or credential regeneration. Helm rollback does not undo external effects of hooks or database migrations; review those before selecting recovery.

## Reference

[Primary documentation](https://helm.sh/docs/helm/helm_upgrade/)

[All procedures](README.md)
