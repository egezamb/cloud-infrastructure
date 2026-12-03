# Unexpected cost increase

> Reference procedure; not a record of a production drill.

## When to use

The monthly bill or a cost anomaly alert shows an unexpected increase.

## Procedure

Group Cost Explorer by service and usage type to find the line that changed. NAT gateway data processing, cross-AZ traffic, log ingestion and forgotten resources are common causes. Check the resource's tags to find its owner.

## Evidence

Record the service, usage type, daily cost before and after, and the change that caused it.

## Stop and recovery criteria

Stop or delete a resource only after its owner confirms it is unused.

## Reference

[Primary documentation](https://docs.aws.amazon.com/cost-management/latest/userguide/manage-ad.html)

[All procedures](README.md)
