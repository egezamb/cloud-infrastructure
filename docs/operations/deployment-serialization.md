# Serialize deployment jobs

> Reference procedure; not a record of a production drill.

## When to use

Two merges can deploy to the same environment at once.

## Procedure

Use an environment-specific concurrency group. Decide whether a running deployment may safely be cancelled; cancelling a migration or remote command may leave work running. Separate build concurrency from deployment concurrency and require the release job to identify its exact artifact.

## Evidence

Test two closely spaced staging releases. Record which revision actually served traffic and whether the earlier job completed, queued or was cancelled.

## Stop and recovery criteria

If overlapping writers are detected, pause promotion and reconcile deployed state first. A green CI job does not establish which revision won the race.

## Reference

[Primary documentation](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-workflow-concurrency)

[All procedures](README.md)
