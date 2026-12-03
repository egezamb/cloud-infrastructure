# Operations reference

These are proposed reference procedures for the architectures in the case studies.
They are not additional claims of client work or executed production drills.
Adapt account, versions, permissions and recovery objectives before use.
Commands and examples are diagnostic guidance, not an automated deployment.

## Procedures

- [Incident triage](incident-triage.md) — An alert or user report indicates the service is unavailable.
- [PostgreSQL logical restore drill](postgres-restore.md) — A scheduled recovery drill must prove a dump can be used.
- [Backup freshness monitoring](backup-freshness.md) — The backup job reports success but recoverability is uncertain.
- [Missing database volume mount](ebs-mount.md) — A replacement host starts while the persistent volume is unavailable.
- [Host disk and inode pressure](disk-pressure.md) — Writes fail or the host reports low disk space.
- [TLS renewal failure](tls-renewal.md) — The certificate approaches expiry or HTTPS negotiation fails.
- [DNS cutover checks](dns-cutover.md) — Traffic needs to move to a replacement endpoint.
- [SSM parameter access diagnosis](ssm-access.md) — An application cannot retrieve its configuration at startup.
- [Terraform plan review](terraform-plan.md) — An infrastructure change is ready for review.
- [Terraform state lock contention](terraform-lock.md) — A plan or apply cannot obtain the state lock.
- [Application rollback decision](deploy-rollback.md) — A new application revision breaks a user workflow.
- [Serialize deployment jobs](deployment-serialization.md) — Two merges can deploy to the same environment at once.
- [OIDC deployment identity review](oidc-deploy.md) — A workflow obtains temporary cloud credentials.
- [Image identity at deployment](image-provenance.md) — A release needs to be traceable to its tested container.
- [Pending Pod diagnosis](kubernetes-pending.md) — A new Pod cannot be scheduled or initialized.
- [Probe design review](kubernetes-probes.md) — Restarts increase during dependency slowness or startup.
- [PVC recovery checks](kubernetes-pvc.md) — A stateful workload cannot mount or reuse its volume.
- [Helm upgrade preflight](helm-upgrade.md) — A chart revision is about to replace a running release.
- [Credential rotation coordination](secret-rotation.md) — A database or service credential must change.
- [Post-incident review template](incident-review.md) — Service has recovered and follow-up work needs owners.
- [ECS task start failure](ecs-task-start.md) — A new ECS task stops before it reaches a running, healthy state.
- [Load balancer 5xx diagnosis](alb-5xx.md) — The Application Load Balancer returns 502, 503 or 504 responses.
- [RDS storage pressure](rds-storage.md) — Free storage on the database instance keeps falling.
- [PostgreSQL connection exhaustion](postgres-connections.md) — Clients fail with too many connections or wait for a connection.
- [Image pull failure](ecr-pull.md) — A task or Pod cannot pull its container image from ECR.
- [CrashLoopBackOff diagnosis](kubernetes-crashloop.md) — A container restarts repeatedly and the Pod shows CrashLoopBackOff.
- [Container memory limits](kubernetes-oom.md) — A container is terminated with reason OOMKilled.
- [Node drain for maintenance](kubernetes-drain.md) — A node must be emptied before an upgrade or replacement.
- [Pod disruption budget review](kubernetes-pdb.md) — A drain or rollout waits because a disruption budget allows no eviction.
- [Autoscaler not scaling](kubernetes-hpa.md) — Load rises but the HorizontalPodAutoscaler does not add replicas.
- [Service without endpoints](kubernetes-service.md) — Requests to a Service fail although its Pods are running.
- [Network policy change review](kubernetes-networkpolicy.md) — A new or changed NetworkPolicy is about to apply to a namespace.
- [Stuck Helm release](helm-stuck-release.md) — A release is left in pending-install, pending-upgrade or failed state.
- [Terraform drift detection](terraform-drift.md) — Infrastructure may have been changed outside Terraform.
- [Provider version upgrade](terraform-providers.md) — A Terraform provider needs a new major or minor version.
- [Leaked credential response](leaked-credential.md) — A credential appears in a commit, log, ticket or chat.
- [Workflow dependency pinning](actions-pinning.md) — A GitHub Actions workflow uses third-party actions.
- [Alarm review](cloudwatch-alarms.md) — An alarm fires too often, never fires, or stays in insufficient data.
- [Unexpected cost increase](cost-anomaly.md) — The monthly bill or a cost anomaly alert shows an unexpected increase.
- [Image vulnerability triage](image-vulnerabilities.md) — An image scan reports new vulnerabilities.
