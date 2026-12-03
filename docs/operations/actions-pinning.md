# Workflow dependency pinning

> Reference procedure; not a record of a production drill.

## When to use

A GitHub Actions workflow uses third-party actions.

## Procedure

Pin each third-party action to a full commit SHA and note the version in a comment. Set the workflow's default `permissions` to the minimum and grant more per job. Let Dependabot propose updates so pins do not go stale.

## Evidence

Record each action, its pinned SHA and the permissions each job needs.

## Stop and recovery criteria

A tag can be moved by the action's owner; do not treat a version tag as immutable.

## Reference

[Primary documentation](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions)

[All procedures](README.md)
