# Image identity at deployment

> Reference procedure; not a record of a production drill.

## When to use

A release needs to be traceable to its tested container.

## Procedure

Record the source revision and resulting image digest after the build. Promote that same artifact between environments instead of rebuilding. Treat a commit-shaped tag as a naming convention, not an immutability guarantee. Inspect the running workload image ID after rollout.

## Evidence

Keep the build run, digest, scan result and deployment revision together. If signing or attestations are enabled, verify the expected signer identity as well as signature validity.

## Stop and recovery criteria

Stop promotion if the deployed digest differs from the tested artifact. Retain previous known-good artifacts for the rollback window and check their schema compatibility.

## Reference

[Primary documentation](https://kubernetes.io/docs/concepts/containers/images/)

[All procedures](README.md)
