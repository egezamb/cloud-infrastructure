# PostgreSQL connection exhaustion

> Reference procedure; not a record of a production drill.

## When to use

Clients fail with too many connections or wait for a connection.

## Procedure

Count connections by application, user and state in `pg_stat_activity`. Idle connections held by large pools are the usual cause, not traffic. Size each pool so the total across all replicas and jobs stays below `max_connections` minus the reserved slots.

## Evidence

Record the connection count per client, the pool settings per service and the replica count at the time.

## Stop and recovery criteria

Do not raise `max_connections` without checking memory per connection; terminate only sessions you can attribute.

## Reference

[Primary documentation](https://www.postgresql.org/docs/current/runtime-config-connection.html)

[All procedures](README.md)
