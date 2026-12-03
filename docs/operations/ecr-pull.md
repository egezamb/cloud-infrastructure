# Image pull failure

> Reference procedure; not a record of a production drill.

## When to use

A task or Pod cannot pull its container image from ECR.

## Procedure

Confirm the image tag or digest exists in the repository and region the task uses. Check the execution role's ECR and KMS permissions, and that the subnet reaches ECR through a NAT gateway or VPC endpoints for `ecr.api`, `ecr.dkr` and S3.

## Evidence

Record the exact image reference, the error text, the role used and the network path.

## Stop and recovery criteria

A missing image is a release problem, not an infrastructure one; do not retag an untested image to make the pull succeed.

## Reference

[Primary documentation](https://docs.aws.amazon.com/AmazonECR/latest/userguide/common-errors-docker.html)

[All procedures](README.md)
