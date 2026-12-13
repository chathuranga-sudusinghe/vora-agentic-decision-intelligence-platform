# ADR: Minimum Vora ADIP backend hosting

Status: accepted for implementation, 2026-09-15.
Scope: bounded Vora ADIP backend demonstration hosting and its shared Vora DNS record.

Documentation framing was updated under Issue #133. Issue #157 updated the
project name and linked the later deployment evidence. The original decision
date, hosting controls, resource limits, and rationale are preserved.
Infrastructure changes require separate authorization. See the
[deployment runbook](../deployment/ADIP_BACKEND_FIRST.md#historical-deployment-evidence)
for the recorded HTTPS deployment and its verification limits.

## Decision

Deploy one FastAPI backend task on ECS Fargate behind an internet-facing ALB.
Use two public subnets in the Vora ADIP VPC, an internet gateway, and task public IPs
for outbound ECR/S3 access. Do not add NAT, a database, frontend service, or
CloudFront. Task ingress on port 8000 is permitted only from the ALB security group.
Start with 0.5 vCPU and 1 GiB memory; validate the real model before increasing.

The stable public URL is `https://edip.vora-technologies.com`. Port 80 redirects
to HTTPS. The HTTPS listener allows GET/HEAD only on /health, /ready, /docs and
/openapi.json. The schema is required for Swagger UI; it documents forecasting
but does not permit executing it through the ALB. All other paths and methods
return 403, including forecast and metrics. CORS is not an authorization control.
Do not submit sensitive data. Authentication remains a prerequisite to exposing
forecasts.

The Vora ADIP Terraform state owns the DNS-validated ACM certificate and ALB
integration. The shared `vora-platform-infrastructure` DNS root owns the
authoritative Route 53 zone and the alias and validation records.

## Model and image delivery

The existing S3 bucket stores model.txt and metadata.json under a reviewed
versioned prefix. Deployments pin both S3 version IDs and SHA-256 hashes.
A short startup module downloads exactly those versions with the task role,
verifies hashes, then starts the existing load-only API. No training occurs.
Publishing the selected real bundle requires an operator action; test bundles
must not be silently promoted.

Terraform owns networking, roles, log group, task definition and service.
The initial service has desired_count=0 until a real image is published.
CD registers a revision based on the Terraform task definition, substitutes
only a digest-pinned backend image, updates the service to one task and waits.
Terraform ignores service task_definition and desired_count to avoid rolling
back a CD release. Every CD run starts from the Terraform-owned template so
reviewed environment/role changes reach the next release.

Terraform also owns a compact CloudWatch operations dashboard and three alarms.
The dashboard covers ECS CPU/memory plus ALB traffic, latency, 5xx responses and
target health. Alarms cover sustained 80% ECS CPU, sustained 80% ECS memory and
unhealthy ALB targets; they intentionally have no notification actions during
the bounded demonstration phase. These metrics and seven-day container logs
support operational diagnosis. Governed records must preserve model identity,
evaluation inputs, outputs, and decision provenance. The [planner MVP architecture](v1.0.0-planner-mvp-architecture.md#system-boundaries-and-ownership)
proposes durable storage for decisions and their audit events.

Existing protected Terraform plan/apply remains first. A protected reusable
application workflow builds and pushes to the existing ECR, rolls out ECS,
verifies running tasks use the intended revision and checks public readiness,
docs/schema plus denied forecast/metrics. Final Release Gate requires both
Terraform and application success when hosting is enabled. Failure blocks gate.
ECS deployment circuit breaker rolls back failed deployments; CD must still
fail when ECS falls back to an older revision.

## Identity and infrastructure ownership

Reuse the existing exact-subject GitHub OIDC release role. Repository variables
provide role/environment/region; no personal-account or long-lived AWS credentials.
Execution role: ECR pull and one log group. Task role: two exact versioned S3
objects. Release role: this service, task family and two PassRole targets.
Bootstrap IAM must be reviewed/applied separately before the hosting root.
Infrastructure IAM uses explicit API actions and the existing `edip` resource
name and tag scope.
Describe/list APIs and ECR authorization require resource "*"; ARN suffix
wildcards represent generated resource IDs, never blanket service permissions.
First-use ECS/ELB service-linked roles may require account administrator creation;
do not change an existing shared role.

## Cost, risks and alternatives

ALB and public IPv4 addresses have ongoing cost even with zero tasks.
One task is not highly available. Logs expire after seven days. Model memory,
startup time and rollback behavior require real deployment evidence.
Model publication, ECR push, Terraform apply, and Git push require separate
authorization. The original decision scoped the temporary HTTP endpoint to
demonstration hosting and excluded secure public forecasting. The later HTTPS
promotion added the listener and redirect documented above. The public routes
remain scoped to health, readiness, and API documentation.

The original decision deferred a second service because it would add cost and
the UI called an unimplemented endpoint. CloudFront was unnecessary for the
accepted HTTP demonstration. Private tasks with NAT would have increased idle
cost. These alternatives remain deferred until justified.

## Validation and rollback

Run Terraform format/validate and inspect saved plans, API/model delivery tests,
Docker build and real-bundle startup. Verify ALB rules statically and with CD.
Rollback by deploying a previous digest using the same workflow/template;
the ECS circuit breaker covers failed health rollouts. For immediate withdrawal,
set desired count to zero or remove public listener rules using reviewed changes.
Do not destroy foundation storage as a hosting rollback.
