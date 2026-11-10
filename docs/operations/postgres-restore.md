# PostgreSQL logical restore drill

> Reference procedure; not a record of a production drill.

## When to use

A scheduled recovery drill must prove a dump can be used.

## Procedure

Use a separate database instance with no application traffic or outbound integrations. Match the source major version first. Inventory required roles and extensions; a single-database dump does not include cluster-wide roles. For a custom-format archive, inspect its table of contents with pg_restore --list before restoring into an empty drill database.

## Evidence

Record backup timestamp, dump format, client/server versions, restore duration and failed statements. Check representative row counts, constraints and an application read using a test account.

## Stop and recovery criteria

Never use the live database as the drill target. A readable archive is not a successful restore. Delete the isolated drill resources only after recording the result.

## Reference

[Primary documentation](https://www.postgresql.org/docs/16/backup-dump.html)

[All procedures](README.md)
