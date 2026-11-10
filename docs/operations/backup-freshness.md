# Backup freshness monitoring

> Reference procedure; not a record of a production drill.

## When to use

The backup job reports success but recoverability is uncertain.

## Procedure

Track the last successful dump and upload separately. Inspect object size, expected naming prefix and completion timestamp. An empty dump or a failed pipeline stage must not update the success marker. Choose an alert threshold from the actual backup schedule and recovery-point objective.

## Evidence

Record the object version or checksum, job exit status and age of the newest complete backup. Keep operational metadata separate from database contents.

## Stop and recovery criteria

If the newest copy is late, preserve the previous valid copy and investigate the job. Close the incident only after a fresh backup and a restore check; an upload alone is insufficient.

## Reference

[Primary documentation](https://www.postgresql.org/docs/16/backup-dump.html)

[All procedures](README.md)
