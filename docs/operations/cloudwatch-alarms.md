# Alarm review

> Reference procedure; not a record of a production drill.

## When to use

An alarm fires too often, never fires, or stays in insufficient data.

## Procedure

Check what the alarm treats missing data as; a service that stops reporting can look healthy. Compare the threshold and evaluation periods with real incidents. Confirm the action reaches someone who can respond.

## Evidence

Record the metric, threshold, periods, missing data setting and recent state changes.

## Stop and recovery criteria

Do not silence a noisy alarm without replacing it with one that would catch the same failure.

## Reference

[Primary documentation](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/AlarmThatSendsEmail.html)

[All procedures](README.md)
