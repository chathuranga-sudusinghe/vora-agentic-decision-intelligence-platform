# Vora ADIP backend demonstration deployment runbook

## Current implementation status

The [accepted hosting ADR](../architecture/adr-minimum-aws-hosting.md)
defines a bounded HTTPS demonstration. The
[backend hosting module](../../infra/terraform/modules/backend-hosting/)
redirects HTTP to `https://edip.vora-technologies.com`. The HTTPS listener
forwards GET and HEAD for `/health`, `/ready`, `/docs`, and `/openapi.json`.
Other HTTPS requests, including forecast and metrics requests, receive 403.
Swagger loads its schema from `/openapi.json`. The task security group accepts
port 8000 only from the ALB.

Hosting defaults off in Terraform. When first created, the service has zero
tasks. With hosting enabled, CD starts one task after smoke-testing the image
with the approved bundle and publishing the image to ECR. The task stages the
two pinned S3 object versions, verifies their SHA-256 hashes, and loads the
predictor before reporting readiness. See the
[bundle delivery code](../../src/vora_adip/app/core/model_delivery.py) and
[release workflow](../../.github/workflows/application-deploy.yml).

### Historical deployment evidence

[PR #119](https://github.com/chathuranga-sudusinghe/vora-agentic-decision-intelligence-platform/pull/119)
records the backend release trigger after hosting was enabled.
[PR #126](https://github.com/chathuranga-sudusinghe/vora-agentic-decision-intelligence-platform/pull/126)
and the [promotion in PR #127](https://github.com/chathuranga-sudusinghe/vora-agentic-decision-intelligence-platform/pull/127)
record ACM issuance, Route 53 configuration, a successful Terraform apply, a
no-change post-apply plan, HTTP 301, and HTTPS 200 for health, readiness, and
docs. These are historical reports. Current availability, image digest, bundle
identity, live permissions, and sustained operation were not verified for Issue #157.

The original hosting preview recorded unapplied bootstrap permissions, an empty
artifact bucket, and unsaved placeholder model versions. Those observations
describe the initial review. Use fresh evidence for any new rollout.

### Prerequisites for a separately approved rollout

1. Verify the bootstrap hosting permissions before relying on the plan and apply
   roles. Review any needed bootstrap update separately from the foundation.
2. Verify the effective GitHub environment policy and exact AWS OIDC trust.
   The current workflow derives the environment subject from
   `github.repository` and `AWS_TERRAFORM_APPLY_ENVIRONMENT`. For the canonical
   repository and an environment named `production`, the expected input is
   `repo:chathuranga-sudusinghe/vora-agentic-decision-intelligence-platform:environment:production`.
   The historical configuration used
   `repo:chathuranga-sudusinghe/enterprise-decision-intelligence-platform-edip:environment:production`.
   Review the actual subject and existing allowlist before any trust change.
   Bootstrap apply and foundation release-role trust are separate operations.
3. Verify Docker is available in the Linux/WSL execution environment for locally
   authorized image checks.
4. Verify the approved artifact selector. Publication requires both S3 object
   version IDs and SHA-256 hashes for the approved real bundle.
5. Check that the account already has the ECS and ELB service-linked roles.
   Their absence requires an administrator to create the standard service-linked
   roles. This implementation does not modify shared account roles.
6. Review the ongoing cost of the ALB and public IPv4 addresses plus one
   0.5-vCPU/1-GiB task. One task is not highly available.

## Environment and model publication

These procedures are Owner-operated and require approval for the specific
operation. Run from the repository root with authorized short-lived AWS
credentials. Keep AWS access keys out of GitHub secrets and images.

```bash
ADIP_REPO=$(gh repo view --json nameWithOwner --jq .nameWithOwner)
export AWS_REGION=$(gh variable get AWS_REGION --repo "$ADIP_REPO")
export TF_VAR_aws_region="$AWS_REGION"
export TF_VAR_artifact_bucket_name=$(gh variable get AWS_ARTIFACT_BUCKET_NAME --repo "$ADIP_REPO")
export TF_VAR_github_oidc_provider_arn=$(gh variable get AWS_GITHUB_OIDC_PROVIDER_ARN --repo "$ADIP_REPO")
export TF_VAR_github_actions_release_oidc_subjects=$(gh variable get AWS_RELEASE_OIDC_SUBJECTS_JSON --repo "$ADIP_REPO")
ADIP_ENVIRONMENT=$(gh variable get AWS_TERRAFORM_APPLY_ENVIRONMENT --repo "$ADIP_REPO")
# Pass the environment subject separately. Terraform preserves the existing set.
export TF_VAR_github_actions_release_environment_subject="repo:$ADIP_REPO:environment:$ADIP_ENVIRONMENT"

# Historical candidate: artifacts/models/favorita_time_aware_origin_20170730_20260907T064049Z
# Set ADIP_MODEL_DIR to the separately reviewed bundle for this operation.
: "${ADIP_MODEL_DIR:?Set ADIP_MODEL_DIR to the approved bundle path}"
ADIP_MODEL_PREFIX="models/$(basename "$ADIP_MODEL_DIR")"
ADIP_MODEL_VERSION=$(aws s3api put-object \
  --bucket "$TF_VAR_artifact_bucket_name" --key "$ADIP_MODEL_PREFIX/model.txt" \
  --body "$ADIP_MODEL_DIR/model.txt" --if-none-match '*' --query VersionId --output text)
ADIP_METADATA_VERSION=$(aws s3api put-object \
  --bucket "$TF_VAR_artifact_bucket_name" --key "$ADIP_MODEL_PREFIX/metadata.json" \
  --body "$ADIP_MODEL_DIR/metadata.json" --if-none-match '*' --query VersionId --output text)
ADIP_MODEL_HASH=$(sha256sum "$ADIP_MODEL_DIR/model.txt" | cut -d ' ' -f1)
ADIP_METADATA_HASH=$(sha256sum "$ADIP_MODEL_DIR/metadata.json" | cut -d ' ' -f1)
export TF_VAR_model_bundle=$(jq -cn \
  --arg prefix "$ADIP_MODEL_PREFIX" \
  --arg model_version_id "$ADIP_MODEL_VERSION" \
  --arg metadata_version_id "$ADIP_METADATA_VERSION" \
  --arg model_sha256 "$ADIP_MODEL_HASH" \
  --arg metadata_sha256 "$ADIP_METADATA_HASH" \
  '$ARGS.named')
export TF_VAR_hosting_enabled=true
```

The publication commands deliberately refuse overwriting existing keys. If keys
already exist, verify the existing object versions/hashes or choose a new reviewed
prefix. Do not upload the small local-api-test bundles as the selected forecasting bundle.

## Review and apply the hosting plan

Only after the reviewed bootstrap IAM plan is applied:

```bash
terraform -chdir=infra/terraform/aws init -input=false \
  -backend-config="bucket=$(gh variable get AWS_TERRAFORM_STATE_BUCKET --repo "$ADIP_REPO")" \
  -backend-config="key=$(gh variable get AWS_TERRAFORM_STATE_KEY --repo "$ADIP_REPO")" \
  -backend-config="region=$AWS_REGION" \
  -backend-config=encrypt=true -backend-config=use_lockfile=true
terraform -chdir=infra/terraform/aws plan -input=false -out=hosting.tfplan
terraform -chdir=infra/terraform/aws show -no-color hosting.tfplan
# Execute only following a separate review/authorization:
terraform -chdir=infra/terraform/aws apply hosting.tfplan
terraform -chdir=infra/terraform/aws output -raw public_application_url
```

An initial apply creates a service with zero desired tasks. Verify application
readiness after deployment.
With the real selector and environment trust, the plan also changes release-role
trust. Do not replace its subject set with a single subject.

## HTTPS and shared DNS deployment order

For initial provisioning, the Vora Route 53 zone is authoritative and the ACM
certificate belongs to the Vora ADIP state. Deploy the cross-state dependency in
this reviewed order:

1. Apply the reviewed Vora ADIP bootstrap IAM update if required.
2. Create only `module.hosting[0].aws_acm_certificate.backend` from a separately
   reviewed targeted plan, then read `acm_dns_validation_records`.
3. Pass its single object to the Vora DNS root as
   `TF_VAR_edip_acm_validation_record`; review and apply the alias and validation
   CNAME plan there.
4. Review and apply a fresh full Vora ADIP plan. ACM validation completes before the
   HTTPS listener is created; the four existing public rules move to HTTPS and
   port 80 becomes a redirect.
5. Verify HTTPS allowed/denied routes and confirm HTTP returns 301.

This staged handoff is necessary because ACM generates the validation token only
after certificate creation and the two repositories intentionally use separate
Terraform states. No registrar or DNS-console change is required.

## GitHub release configuration and deployment

After approval, configure these repository variables consistently with the reviewed
Terraform inputs (these commands write GitHub configuration):

```bash
gh variable set AWS_MODEL_BUNDLE_JSON --repo "$ADIP_REPO" --body "$TF_VAR_model_bundle"
gh variable set AWS_RELEASE_OIDC_SUBJECTS_JSON --repo "$ADIP_REPO" --body "$TF_VAR_github_actions_release_oidc_subjects"
gh variable set AWS_HOSTING_ENABLED --repo "$ADIP_REPO" --body true
```

The [release orchestrator](../../.github/workflows/release-orchestrator.yml)
starts on matching pushes to `main`. With `AWS_TERRAFORM_AUTOMATION_ENABLED=true`,
it creates a Terraform plan and applies that saved plan in the configured
environment. With `AWS_HOSTING_ENABLED=true` it passes the deployment contract to
the backend workflow after successful Terraform execution. The backend workflow
uses the same environment for build, approved-bundle smoke check, ECR publication,
and digest-based ECS rollout. **Vora ADIP Release Gate** requires Terraform success
and, when hosting is enabled, application success. Verify both environment
protection and the [actual release path filters](pr-ci.md#production-release-trigger-boundary--issue-144)
before approving a release. The filter includes `infra/terraform/aws/**` and
`infra/terraform/aws-bootstrap/**`, including both READMEs.

For a separately authorized manual first image release after infrastructure apply:

```bash
export DEPLOYMENT=$(terraform -chdir=infra/terraform/aws output -json application_hosting)
ADIP_ECR=$(jq -r .repository_url <<< "$DEPLOYMENT")
ADIP_IMAGE_TAG="$(git rev-parse HEAD)-$(date -u +%Y%m%dT%H%M%SZ)"
docker build --platform linux/amd64 -t "$ADIP_ECR:$ADIP_IMAGE_TAG" .
# Smoke-test this image and the reviewed bundle before pushing (workflow contains
# the complete test). Do not skip it because the Terraform plan is valid.
aws ecr get-login-password | docker login --username AWS --password-stdin "${ADIP_ECR%%/*}"
docker push "$ADIP_ECR:$ADIP_IMAGE_TAG"
ADIP_DIGEST=$(aws ecr describe-images --repository-name "${ADIP_ECR#*/}" \
  --image-ids "imageTag=$ADIP_IMAGE_TAG" --query 'imageDetails[0].imageDigest' --output text)
export IMAGE_DIGEST_URI="$ADIP_ECR@$ADIP_DIGEST"
python3 .github/scripts/deploy_backend.py
ADIP_URL=$(terraform -chdir=infra/terraform/aws output -raw public_application_url)
curl --fail "$ADIP_URL/ready"
# Open $ADIP_URL/docs in a browser.
# Forecast and metrics must return 403; never bypass the ALB with task ingress.
```

The automated workflow smoke-tests the approved real bundle before publishing.
The [deploy script](../../.github/scripts/deploy_backend.py) verifies that the
intended ECS revision completed with one running task and checks allowed GET
routes, denied routes, and the readiness response. The workflow fails on an ECS
rollback to an earlier revision. The ECS circuit breaker covers failed ECS
rollouts. A failure in the script's post-rollout HTTP checks fails the release
without an automatic rollback from the script. Recover through a separately
authorized deployment of a known-good digest using the reviewed template and
bundle inputs.
CloudWatch logs are in /ecs/<prefix>-<environment>-backend and expire in seven days.
Terraform ignores service desired_count and task_definition; every release uses
the current Terraform template so configuration updates are not lost.

## CloudWatch operational monitoring

The Terraform-defined dashboard displays standard AWS metrics for ECS CPU and memory,
ALB request count and target response time, load-balancer and target HTTP 5xx
errors, and healthy/unhealthy target counts. Three alarms identify an unhealthy
target for two consecutive minutes, or average ECS CPU or memory at or above 80%
for 15 minutes. Missing data is non-breaching because the backend task may be
deliberately stopped. The alarms have no SNS or email actions in this phase.

CloudWatch provides short-term operational evidence about service health,
resource pressure, traffic, latency and failures. Container logs remain in the
existing seven-day log group. Governed records must preserve evaluation inputs,
model identity, outputs, and decision provenance separately from operational
telemetry. The [planner MVP architecture](../architecture/v1.0.0-planner-mvp-architecture.md#system-boundaries-and-ownership)
proposes durable storage for decisions and their audit events.
