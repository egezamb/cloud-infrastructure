# RDS storage pressure

> Reference procedure; not a record of a production drill.

## When to use

Free storage on the database instance keeps falling.

## Procedure

Check `FreeStorageSpace` over at least a week to tell steady growth from a sudden jump. Look for long-running transactions, replication slots or large temporary files that hold space. Confirm whether storage autoscaling is enabled and what its maximum is.

## Evidence

Record the growth rate, the largest tables and indexes, and the autoscaling settings.

## Stop and recovery criteria

Allocated storage cannot be reduced later; increase it deliberately rather than in repeated emergency steps.

## Reference

[Primary documentation](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PIOPS.Autoscaling.html)

[All procedures](README.md)
