# ECS task start failure

> Reference procedure; not a record of a production drill.

## When to use

A new ECS task stops before it reaches a running, healthy state.

## Procedure

Read the stopped reason and the container exit code from `aws ecs describe-tasks` before restarting anything. Separate image pull errors, missing secrets or parameters, failed health checks and application exits; each has a different owner. Compare the task definition revision with the last one that ran.

## Evidence

Record the task ARN, task definition revision, stopped reason, exit code and the last log lines from the container's log group.

## Stop and recovery criteria

Stop redeploying when the same stopped reason repeats; another attempt only adds noise. Roll back to the previous task definition revision if users are affected.

## Reference

[Primary documentation](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/stopped-task-errors.html)

[All procedures](README.md)
