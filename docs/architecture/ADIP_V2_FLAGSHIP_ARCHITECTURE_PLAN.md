# Vora ADIP Version 2 Flagship Architecture Plan

| Field | Value |
|---|---|
| Status | Approved V2 target architecture with a separately identified implementation baseline |
| Project | Vora Agentic Decision Intelligence Platform (Vora ADIP) |
| Architecture style | Capability-oriented modular monolith |
| Canonical cloud target | Amazon Web Services (AWS) |
| Engineering framework | Enterprise AI/ML Engineering Framework v2.1.0 |
| Project-management model | Approved GitHub Issues |
| Production-readiness claim | None |

## 1. Purpose and authority

This document defines the approved target architecture for Vora ADIP's inventory and demand-planning decisions. It records system boundaries, technology direction, engineering principles, delivery gates, evaluation requirements, and unresolved decisions.

It is a design authority, not proof that a component has been implemented, deployed, or operated. Current truth comes from verified repository code, tests, data manifests, reviewed implementation records, and deployment evidence. Target components shown here require separately approved implementation work.

Supporting authorities are:

- [Engineering Delivery Workflow](../governance/ADIP_ENGINEERING_DELIVERY_WORKFLOW.md);
- [AWS Canonical Cloud Migration Audit](../audits/AWS_CANONICAL_CLOUD_MIGRATION_AUDIT.md);
- [Favorita Dataset Source and Governance](../governance/FAVORITA_DATASET_SOURCE_AND_GOVERNANCE.md);
- [Favorita Forecasting Experiment Design](../forecasting/favorita/FAVORITA_FORECASTING_EXPERIMENT_DESIGN.md);
- [Favorita Temporal Validation Design](../forecasting/favorita/FAVORITA_TEMPORAL_VALIDATION_DESIGN.md); and
- [Favorita Temporal Validation Contract](../forecasting/favorita/FAVORITA_TEMPORAL_VALIDATION_CONTRACT.md).

## 2. Vision and decision scope

The V2 target combines governed internal knowledge, approved external evidence, demand forecasting, inventory-risk analytics, deterministic policy controls, bounded LangGraph orchestration, Human-in-the-Loop approval, and controlled enterprise actions.

An authorized decision-maker should be able to determine:

- what is happening and which data supports it;
- what is forecast to happen and with what uncertainty;
- which inventory or service risk follows;
- what action is recommended and which deterministic rules apply;
- whether the evidence is sufficient or the system must abstain;
- who must approve an action; and
- what was executed, against which versioned inputs, with what outcome.

Vora ADIP prioritizes decision quality, safety, traceability, and recoverability over increasing agent autonomy. Authority comes from enforceable policy and authorized human decisions. Irreversible actions require explicit human authorization.

## 3. Framework and project-management alignment

The Enterprise AI/ML Engineering Framework v2.1.0 supplies the engineering lifecycle and quality-gate layer:

```text
Problem -> Data -> Baseline -> Advanced AI -> Evaluation -> Delivery -> Production -> Maintenance
```

The lifecycle is not a project schedule. Approved GitHub Issues provide the active
execution-management layer, subject to [AGENTS.md](../../AGENTS.md):

```text
Finding/problem
-> proposed issue content
-> review and explicit approval
-> issue creation
-> local branch command
-> separately authorized implementation and proportional validation
-> review and authorized pull request to dev
-> acceptance decision
-> separately approved release checkpoint to main
-> explicitly authorized deployment workflow
```

An applicable existing issue may be reused. Issue creation does not authorize
implementation or consequential operations. A work item may traverse several
framework stages, and a framework gate may span several issues. Historical
planning identifiers remain evidence references rather than active execution authority.

## 4. Architecture principles

1. **Decision before technology.** Every capability must serve a defined decision, user, outcome, or risk.
2. **Evidence before assertion.** Recommendations link to admissible evidence and versioned analytical artifacts.
3. **Baseline before advanced AI.** Advanced approaches must be compared fairly with credible simpler alternatives.
4. **Capability ownership.** Online behavior is grouped into bounded capabilities inside one modular monolith.
5. **Offline/online separation.** Ingestion, training, evaluation, and bulk scoring remain under `pipelines/`; online serving remains under `app/`.
6. **Deterministic safety.** Critical calculations, authorization, policy evaluation, approval requirements, idempotency, and irreversible-action checks remain deterministic.
7. **Least autonomous authority.** A workflow stage receives only the context and tools required for its responsibility.
8. **Abstention is valid.** Missing, conflicting, stale, unauthorized, or insufficient evidence must not be converted into confidence.
9. **Human accountability.** Named people approve consequential decisions and remain accountable for accepted risk.
10. **Immutable provenance.** Data, features, models, prompts, policies, evidence, and releases are versioned and checksummed.
11. **Durable state for durable decisions.** Workflow, approval, execution, and audit state survive process restarts.
12. **Observability is not audit.** Operational telemetry, model traces, and authoritative business records have distinct owners.
13. **One canonical cloud direction.** AWS is the deployment target. The [minimum hosting ADR](ADR_ADIP_MINIMUM_AWS_HOSTING.md) covers the bounded backend demonstration. Detailed V2 production topology requires a dedicated ADR.
14. **Small reversible changes.** Work is delivered through bounded branches, reviewed pull requests, validation, and explicit rollback.
15. **Claims match evidence.** Static validation, local tests, CI, deployment, and live operation are reported separately.

## 5. Capability-oriented modular monolith

The repository has one FastAPI backend, a Next.js frontend baseline, and offline pipelines. The following **target layout** retains those top-level areas and assigns the planned online capabilities to bounded packages within one backend.

```text
ui/                         Next.js user experience
app/
|-- core/                   configuration, logging, shared technical controls
|-- rag/                    governed online retrieval and generation
|-- forecasting/            online forecast access and artifact compatibility
|-- workflows/              LangGraph state, routing, and bounded stages
|-- approvals/              durable HITL decisions
|-- audit/                  durable business and execution evidence
`-- integrations/          approved MCP and enterprise adapters
pipelines/
|-- ingestion/              offline data and corpus ingestion
|-- features/               reproducible feature construction
|-- training/               baseline and model training
|-- evaluation/             temporal validation and comparative evaluation
`-- publication/            approved artifact packaging and promotion
```

Create target packages only when implementing their capabilities. Retain the existing `app/` and `pipelines/` Python layout and the modular monolith for the initial delivery. A future service split requires evidence of independent scaling, security, reliability, or team-ownership need and an approved ADR.

## 6. User experience and API

### Next.js

The target frontend provides authenticated, accessible views for decision cases, evidence, forecasts, uncertainty, risks, approval queues, execution status, and audit history. It must expose loading, stale-data, insufficient-evidence, rejected, failed, and recovery states without presenting generated prose as verified fact.

### FastAPI

In V2, FastAPI will own typed request/response contracts, authentication and tenant context, authorization, capability orchestration, stable error codes, idempotency, correlation identifiers, health/readiness boundaries, and OpenAPI evidence. The current load-only API and its validation boundaries are listed in [Section 12](#12-current-state-and-target-state-boundary).

External providers remain adapters behind typed interfaces. Business behavior must be testable without live network access, while credentialed integration evidence is validated separately.

## 7. Analytical and AI capabilities

### 7.1 Forecasting and inventory risk

The forecasting baseline is grounded in the governed Favorita data and controlled evaluation foundation. The principal hypothesis comparison was Contextual LightGBM versus Proposed Time-Aware LightGBM. The Proposed Time-Aware LightGBM adds leakage-safe temporal and time-series features to the same Contextual LightGBM baseline; this added feature group was the intended experimental difference. SCRUM-18 froze the implemented feature contracts, SCRUM-59 froze the shared Trial 0 model configuration, and SCRUM-19 completed the protected final-holdout evaluation. Time-Aware LightGBM is the selected forecasting approach. Credible naive or statistical baselines may provide secondary reference evidence, but they are not the principal hypothesis comparison.

The current temporal contract uses direct horizon-aware global forecasting for `unit_sales`, exact horizons 1 through 16, and no recursive prediction feedback. The approved four-fold expanding-window design covers modeling and evaluation targets from `2017-01-01` through `2017-07-30`; the protected final holdout covers `2017-07-31` through `2017-08-15`. The linked forecasting documents define the exact boundaries.

Forecast artifacts must identify their dataset, feature schema, model, baseline, training window, evaluation protocol, generation time, compatibility status, uncertainty representation, and checksum. Online services resolve approved immutable artifacts rather than developer-local “latest” files.

Inventory-risk calculations remain deterministic and distinguish forecast uncertainty, stock position, expected receipts, lead-time assumptions, service targets, shortage exposure, and recommendation confidence.

### 7.2 Internal RAG

Pinecone is the target semantic/vector retrieval service for approved internal knowledge. It is not the owner of source documents, access decisions, approvals, workflow state, or the business audit record.

A governed RAG corpus requires:

- an approved source registry with authority, ownership, licence, sensitivity, and freshness;
- stable document, chunk, corpus, and ingestion identifiers;
- tenant and document access control from ingestion through retrieval;
- embedding/index/namespace compatibility manifests;
- deletion, supersession, and re-index controls;
- retrieval baselines and predeclared metrics;
- grounding, citation, abstention, stale-source, conflict, and injection evaluation.

Claude is the target language-model direction for evaluated generation and reasoning use cases. Provider and model versions remain explicit, replaceable configuration and require separate quality, safety, cost, and data-handling evaluation.

### 7.3 Approved external evidence and benchmarking

External evidence enters Vora ADIP only through a reviewed source registry. Each source records authority, licence or terms, permitted use, freshness, schema, geography, units, sensitivity, retrieval method, version, and supersession.

Benchmarking compares compatible internal and external measures. It must record normalization, comparability, uncertainty, missing coverage, source version, and limitations. It must not manufacture equivalence or causal conclusions.

### 7.4 LangGraph workflow

The target assigns bounded, typed stage orchestration to LangGraph and requires separate controls for authorization, deterministic safety, approval persistence, and audit ownership.

A target workflow can include:

1. request and identity validation;
2. internal evidence retrieval;
3. approved external evidence retrieval;
4. forecasting and inventory-risk analysis;
5. evidence-sufficiency and uncertainty assessment;
6. deterministic safety and authorization;
7. recommendation assembly;
8. Human-in-the-Loop review;
9. controlled execution; and
10. outcome and audit recording.

Every transition has defined input, output, failure, retry, timeout, and terminal behavior. Durable resume must revalidate identity, approval, policy, and material inputs.

### 7.5 HITL and deterministic safety

Human approval binds a known actor to a specific versioned decision and action. Material input changes, expiry, policy changes, or authorization changes invalidate or require revalidation of approval.

Deterministic controls own:

- identity, tenant, and role checks;
- evidence sufficiency and staleness rules;
- materiality and approval thresholds;
- hard business constraints;
- action allowlists;
- idempotency and duplicate suppression;
- separation of duties where required; and
- post-action reconciliation.

### 7.6 Controlled MCP

The V2 target uses MCP as a governed integration interface. Tool authorization must be enforced by deterministic controls at the execution boundary, independently of the protocol. The target requires narrowly scoped, versioned, allowlisted tools with separate read and write permissions. Credentials must remain with the approved server or secret broker. High-impact actions require deterministic checks, explicit approval, idempotency, bounded retries, and reconciliation.

The [SAP S/4HANA read-only inventory exception pilot ADR](ADR_SAP_READ_ONLY_INVENTORY_PILOT.md) is a feasibility proposal. The design, fixture implementation, and any tenant access require separate approval. No SAP adapter, approved live data access, or evaluated inventory exception workflow is evidenced here.

## 8. Data, state, and artifact ownership

| Technology | Target responsibility | Must not own |
|---|---|---|
| PostgreSQL | Structured durable application, workflow, HITL, execution, policy-reference, and audit state | Large binary artifacts or vector retrieval |
| Pinecone | Semantic/vector retrieval for approved governed corpora | Source authority, approvals, business state, or audit truth |
| Amazon S3 | Large datasets, model packages, manifests, evaluation reports, evidence payloads, and suitable release artifacts | Transactional approval or authorization state |
| AWS Secrets Manager | Production secrets, keys, certificates, and secret references | Ordinary business data or model artifacts |
| Amazon CloudWatch | Logs, metrics, traces, alerts, and operational diagnostics | Authoritative business decisions or approval records |

Generated data and artifacts remain outside Git. Manifests record immutable IDs, schema/version, producer revision, inputs and checksums, parameters, environment, coverage, validation, approval state, storage URI, retention, and successor/rollback relationships.

## 9. AWS target and delivery architecture

### Implemented backend demonstration definitions

The [minimum backend hosting ADR](ADR_ADIP_MINIMUM_AWS_HOSTING.md) defines the
accepted demonstration decision. The [AWS Terraform root](../../infra/terraform/aws/)
defines private ECR repositories and versioned S3 artifact storage with OIDC
trust. Optional hosting uses a [backend module](../../infra/terraform/modules/backend-hosting/)
for one ECS Fargate task behind an HTTPS ALB, ACM and shared DNS integration,
CloudWatch logs, an operations dashboard, and three alarms. Infrastructure
definitions default hosting off. The ALB forwards GET and HEAD for health,
readiness, docs, and OpenAPI only. Public forecast and metrics requests are denied.

The [release orchestrator](../../.github/workflows/release-orchestrator.yml)
selects matching pushes to `main`. It calls a Terraform plan and protected
saved-plan apply, then a protected backend image build, approved-bundle smoke
check, ECR publication, and ECS deployment when hosting is enabled. The
deployment script checks the intended ECS revision and the public route boundary.
The [PR CI and release routing record](../PR_CI.md) describes repository
configuration. The [backend runbook](../deployment/ADIP_BACKEND_FIRST.md)
documents historical deployment evidence and limits.

### Approved V2 AWS target

AWS is the sole canonical production cloud target. The intended high-level deployment path is:

```text
local development and training
-> local tests, API and Docker validation
-> GitHub pull request and review
-> GitHub Actions CI
-> reviewed merge/release checkpoint to main
-> GitHub Actions CD authenticated through AWS OpenID Connect (OIDC)
-> immutable backend and frontend images in Amazon ECR
-> Amazon ECS Fargate service updates by immutable image digest
-> Application Load Balancer health, readiness, telemetry and rollback evidence
```

Target service responsibilities are:

- **Amazon ECR:** separate immutable backend and frontend OCI images identified by digest;
- **Amazon ECS Fargate:** separate backend and frontend services without training or evaluation workloads;
- **Application Load Balancer:** TLS termination, routing, and service health checks;
- **Amazon S3:** versioned model bundles and large governed artifacts;
- **IAM execution and task roles:** least-privilege image, log, secret, and application access without static AWS credentials;
- **AWS Secrets Manager:** production secret references;
- **PostgreSQL or Amazon RDS for PostgreSQL:** structured durable application and workflow state when persistence is required;
- **Pinecone:** semantic retrieval; and
- **Amazon CloudWatch:** operational logs, metrics, dashboards, alarms, and deployment diagnostics.

The target retains GitHub Actions CI/CD and OIDC with narrowly scoped AWS roles.
The reviewed release merge to `main` requires explicit approval. The target
extends the current backend-only delivery path to publish separate backend and
frontend images, update both ECS services by digest, validate the rollout, and
preserve rollback evidence. Long-lived AWS access keys are forbidden.

Terraform owns the AWS infrastructure lifecycle. The target separates
application delivery from infrastructure provisioning and requires separately
reviewed, environment-appropriate plans and applies. The existing orchestrator
sequences Terraform before its optional backend deployment.

Pre-trained model bundles are published outside Git to versioned S3 keys with manifests and checksums. The backend task obtains the approved bundle through its IAM task role, verifies it into bounded task-local storage, and becomes ready only after `FavoritaBundlePredictor` loads it successfully. AWS serving must not import or run training, feature materialization, Optuna, evaluation, or holdout workflows.

The earlier [AWS migration audit](../audits/AWS_CANONICAL_CLOUD_MIGRATION_AUDIT.md)
records the pre-hosting state when AWS infrastructure and CD had yet to be
defined. The backend ADR and implementation now specify the demonstration
topology and delivery path. Production topology, frontend hosting, durable
persistence, secrets integration, and operational readiness remain future work.

## 10. Security, trust, and observability

Production gates include authenticated identity, tenant isolation, least privilege, secure secret references, encryption, controlled egress, dependency and image review, threat modeling, audit retention, backup/recovery, incident procedures, and tested rollback.

Evaluation must distinguish:

- unit and deterministic contract tests;
- in-process or fake-backed integration tests;
- credentialed external-service tests;
- container construction and startup evidence;
- cloud deployment evidence; and
- sustained operational evidence.

Amazon CloudWatch is the target operational telemetry layer. LangGraph or model-provider traces may support development and evaluation but do not replace the durable business audit store.

## 11. Engineering evaluation and evidence

Vora ADIP is a production-oriented AI/ML engineering platform for evidence-grounded demand
and inventory decisions; this identity is not a production-readiness claim. The
Favorita comparison supplies bounded forecasting evidence. RAG, LangGraph
orchestration, HITL approval, deterministic safety, external evidence, MCP integration,
and enterprise decision workflows remain target capabilities unless implementation
and validation are separately evidenced.

Evaluation requires a defined question, governed data, justified methodology,
declared baselines, reproducible experiments, quantitative and qualitative evidence
where applicable, negative results, uncertainty, threats to validity, and relevant
ethics/licensing review. Original forecasting hypotheses and historical outcomes
remain preserved in the linked experiment design.

Claims such as “reliable,” “trustworthy,” “adaptive,” or “multi-agent” require defined
measures and comparative evidence. Repository size, model complexity, or use of an
LLM does not establish engineering value or novelty.

## 12. Current state and target-state boundary

Implementation paths and linked evidence were reviewed against baseline
`0c2beb00ad39de8c892471b387341a08ecc64374` on 10 December 2026.

| State | Evidence and boundary |
|---|---|
| Implemented forecasting | Governed Favorita features, temporal validation, training, evaluation, and bundle tooling live under [pipelines/](../../pipelines/). The [FastAPI composition](../../app/main.py) loads the configured native bundle at startup, validates model-ready rows at `POST /api/v1/forecast`, and returns point predictions in request order. It exposes health, readiness, OpenAPI, and Prometheus metrics. |
| Implemented offline uncertainty | The [offline interval evaluator](../forecasting/favorita/FAVORITA_FORECAST_UNCERTAINTY.md) uses eligible earlier residuals. Synthetic checks cover the evaluation contract. Empirical interval coverage and widths await separately authorized real-data evaluation. |
| Frontend baseline | [Next.js pages](../../ui/src/app/) exist. The legacy chat page calls `/agents/workflow/run`, which the current backend does not serve. The source supports a frontend baseline only. |
| Bounded validation | The [real-model inference record](../validation/FAVORITA_REAL_MODEL_INFERENCE_VALIDATION.md) reports direct predictor, host API, and Docker parity within the recorded tolerance for one selected bundle. The [Docker record](../validation/FAVORITA_DOCKER_LOCAL_SERVING.md) describes its local test boundary. These checks were reviewed as records. |
| Deployment definitions | Backend container, AWS Terraform and CD definitions, and local Kubernetes, Prometheus, and Grafana assets are present. AWS CloudWatch telemetry and a deployable backend service are defined. See [Section 9](#9-aws-target-and-delivery-architecture). |
| Historical deployment | [HTTPS promotion PR #127](https://github.com/chathuranga-sudusinghe/vora-agentic-decision-intelligence-platform/pull/127) records an issued ACM certificate, completed Terraform apply and no-change post-apply plan, HTTP 301, and HTTPS 200 for health, readiness, and docs. The current running revision, route responses, availability, and sustained operation remain unverified. |
| Approved V2 target | Governed retrieval with Pinecone, evaluated generation, LangGraph stages, deterministic policy, durable identity, human approvals, workflow and audit persistence, inventory-risk analytics, and bounded external evidence and MCP tools. These require separate implementation and validation. |

The recorded forecasting comparison used leakage-safe feature contracts, an
exact 16-day horizon, and the approved four-fold expanding-window design.
Contextual versus Time-Aware LightGBM, paired Optuna tuning with Trial 0 frozen
as the shared final configuration, and the completed SCRUM-19 protected final
holdout are preserved. The recorded result at
`artifacts/evaluation/favorita_scrum_19_final_holdout/` selects Time-Aware
LightGBM. The recorded comparison supports the forecasting model selection
within its evaluation scope. Deployment readiness requires separate evidence.
Fold 4, the largest approved canonical fold, used 313,475,735 training
rows, 1,672,872 validation rows, an approximately 2.6 GiB training Parquet,
approximately 26 minutes elapsed time, approximately 34.7 GiB peak process RAM,
zero swap, and the unchanged LightGBM adapter on a 64 GB CPU machine.

The following remain target work unless separately evidenced:

- real-data uncertainty execution and empirical interval reporting under separate approval;
- optional sensitivity execution under separate approval;
- revision-specific verification of the AWS serving bundle and future artifact promotion under the existing version and checksum contract;
- governed production RAG and approved corpus;
- durable identity, HITL, workflow, and audit persistence;
- controlled enterprise/MCP integrations;
- integrated frontend delivery, evaluated inventory-risk workflows, production controls, sustained operations, and recovery validation.

### Identity migration follow-ups

Each area requires separate scope and approval before implementation. The
listed checks establish which consumers need a compatibility or rollback plan.

| Area | Follow-up and compatibility checks |
| --- | --- |
| Frontend branding and retired workflows | Update legacy labels in the [home page](../../ui/src/app/page.tsx) and [chat page](../../ui/src/app/chat/page.tsx). Decide how to retire or replace the control that calls `/agents/workflow/run`. Verify navigation and fallback behavior against the supported API. |
| Application and runtime identifiers | Inventory user-facing and machine-consumed names, including the default API title in [runtime settings](../../app/core/config.py). Identify consumers and verify compatibility before renaming identifiers used by clients or deployment tooling. |
| Python package and environment variables | Assess the distribution name in [package metadata](../../pyproject.toml) and legacy variables such as `EDIP_FAVORITA_MODEL_BUNDLE_PATH` in [runtime settings](../../app/core/config.py). Define migration and rollback behavior for existing installs, images, and configurations. |
| Monitoring and observability | Map the `edip_` [metric names](../../app/core/monitoring.py) to dashboard queries, alert rules, and runbooks. Verify that queries and alerts work through any transition. |
| CI/CD identity | Inventory required checks, workflow names, concurrency groups, environment references, and old document paths in [release-policy test fixtures](../../.github/scripts/test_release_policy.py). Verify effective GitHub bindings before changing configured names. See the [CI routing record](../PR_CI.md). |
| AWS, Docker, Kubernetes, and Terraform resources | Inventory resource names, image references, deployment manifests, Terraform addresses and state, and external bindings. Verify GitHub OIDC subject compatibility before migrating trust bindings. Assess replacement and downtime risks and define recovery steps before authorizing changes. Start from the [AWS hosting configuration](../../infra/terraform/aws/README.md) and [deployment runbook](../deployment/ADIP_BACKEND_FIRST.md). |

## 13. Historical transition

The project began as the Enterprise Decision Intelligence Platform (EDIP) engineering prototype. Legacy synthetic retail, event-streaming, and orchestration demonstrations, including Kafka and Airflow assets, were removed through bounded cleanup. The project then established the real-data Favorita foundation and moved to the current evidence-based architecture, governance, temporal-validation, and forecasting direction.

This short transition explains provenance without making old implementation details the active roadmap or current project-management model.

## 14. Open decisions requiring human review

Dedicated decisions are still required for:

- AWS account/environment topology, identity, networking, region, RDS decision, Terraform state, scaling, recovery, and cost;
- exact Claude model/provider configuration and evaluation thresholds;
- Pinecone index, namespace, corpus, access, retention, and deletion contracts;
- production identity provider, tenant mapping, and approval authority matrix;
- production forecasting artifact, online feature/input, uncertainty, and promotion contracts;
- first controlled MCP integration and write action;
- operational service objectives, incident ownership, and retention; and
- research protocols involving users, organizations, or sensitive data.

Until approved and implemented, these remain target decisions rather than current operational capability.
