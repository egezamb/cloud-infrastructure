# Host disk and inode pressure

> Reference procedure; not a record of a production drill.

## When to use

Writes fail or the host reports low disk space.

## Procedure

Compare df -h with df -i to distinguish capacity from inode exhaustion. Identify growth in container logs, database files and backup staging directories. Check for deleted files still held open. Determine whether the data filesystem or root filesystem is affected before choosing cleanup.

## Evidence

Record filesystem usage before and after, the growing path and the process responsible. Set a retention policy for generated logs rather than repeatedly deleting files manually.

## Stop and recovery criteria

Do not delete database WAL or run broad volume-prune commands. Restore space through identified expendable files or planned expansion, then verify writes and backup jobs.

## Reference

[Primary documentation](https://docs.docker.com/engine/logging/configure/)

[All procedures](README.md)
