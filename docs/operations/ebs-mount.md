# Missing database volume mount

> Reference procedure; not a record of a production drill.

## When to use

A replacement host starts while the persistent volume is unavailable.

## Procedure

Before starting the database, inspect lsblk -f and findmnt for the intended data path. Match the filesystem UUID to the expected volume inventory. Check attachment state and availability zone. Ensure the database service depends on the correct mount; a directory existing on the root filesystem is not proof of a mounted volume.

## Evidence

Record volume ID in the private incident system, filesystem UUID, mount source and service dependency ordering. Public reports must replace real identifiers.

## Stop and recovery criteria

Keep database writers stopped if the mount cannot be verified. Do not format an apparently empty device. Verify existing database files and ownership before allowing startup.

## Reference

[Primary documentation](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-using-volumes.html)

[All procedures](README.md)
