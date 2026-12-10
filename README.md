<h1 align="center">V O R A</h1>

<p align="center">
  <strong>Agentic Decision Intelligence Platform</strong><br>
  Applied AI · Demand Forecasting · Decision Intelligence
</p>

Vora ADIP is a demand-forecasting and inventory decision-support engineering
project. Its current baseline covers governed retail forecasting, a load-only
FastAPI forecast endpoint, a Next.js frontend baseline, and offline uncertainty
evaluation. The approved V2 design extends this foundation to evidence-grounded
workflows and human oversight. Historical records and runtime identifiers may
use the former Enterprise Decision Intelligence Platform (EDIP) name.

## Contents

- [Overview](#overview) and [implemented capabilities](#implemented-capabilities)
- [Architecture](#architecture) and [forecasting and uncertainty](#forecasting-and-uncertainty)
- [Security, data, and human oversight](#security-data-and-human-oversight)
- [AWS deployment and CI/CD](#aws-deployment-and-cicd)
- [Testing and evaluation](#testing-and-evaluation)
- [Technology stack and repository layout](#technology-stack-and-repository-layout)
- [Local setup](#local-setup)
- [Current limitations](#current-limitations), [roadmap](#roadmap), and [documentation](#documentation)
- [AI Usage](#ai-usage), [About Vora](#about-vora), [Contributing](#contributing), and [License](#license)

## Overview

The project addresses how an inventory planner can review a forecast alongside
its evidence, understand its limitations, and decide whether to investigate,
abstain, or authorize an action.

| State | Evidence |
| --- | --- |
| Implemented | Favorita feature, training, and evaluation pipelines, load-only point forecast API, offline interval evaluator, and a Next.js frontend baseline. |
| Bounded validation | Historical checks covered local serving consistency for one selected bundle and the offline interval contract with synthetic inputs. |
| Deployment definitions | Docker, Terraform, GitHub Actions, and monitoring assets define delivery and demonstration hosting. The current deployed revision and availability require separate evidence. |
| Approved V2 target | Governed retrieval, stateful orchestration, deterministic safety, human approval, bounded enterprise tools, and durable audit records. |
| Future implementation | Integrated decision workspaces, inventory-risk evaluation, V2 controls, and the validation needed for production readiness. |

## Implemented capabilities

- **Forecast engineering.** Governed Favorita feature materialization, temporal
  validation, LightGBM training and evaluation, and versioned model-bundle
  tooling live under [pipelines/](pipelines/).
- **Point forecast serving.** The application loads a native bundle at startup.
  `POST /api/v1/forecast` accepts model-ready feature rows, validates the feature
  contract, and returns predictions in request order. See the
  [API composition](app/main.py), [request schema](app/schemas/forecast.py), and
  [bundle predictor](pipelines/models/favorita_bundle_inference.py).
- **Offline uncertainty.** A separate evaluation pipeline derives prediction
  intervals from eligible earlier residuals. The forecast response contains
  point predictions.
- **Frontend and operations.** The [Next.js baseline](ui/) is present. The API
  exposes `/health`, `/ready`, and Prometheus metrics. Tracked Docker,
  infrastructure, and monitoring assets support engineering validation.

## Architecture

### Implemented forecast serving path

```mermaid
flowchart LR
    Client["Client with model-ready feature rows"] --> API["FastAPI forecast route"]
    API --> Predictor["Load-only bundle predictor"]
    Bundle["Configured native LightGBM bundle and metadata"] --> Predictor
    Predictor --> Response["Ordered point predictions"]
    API --> Status["Health, readiness, and metrics"]
```

Training and data preparation run under `pipelines/` outside the serving path.
The frontend baseline and the forecast route have separate evidence. See the
[historical inference validation record](docs/validation/FAVORITA_REAL_MODEL_INFERENCE_VALIDATION.md)
for the direct, host API, and Docker paths that were exercised.

### Approved V2 workflow and retrieval target

```mermaid
flowchart LR
    Planner["Planner or approver"] --> UI["Next.js decision workspace"]
    UI --> API["FastAPI capability modules"]
    API --> Workflow["LangGraph controlled workflow"]
    Workflow --> Retrieval["Tenant-scoped Pinecone retrieval and approved external evidence"]
    Workflow --> Analytics["Forecasting and inventory-risk analytics"]
    Retrieval --> Gate["Deterministic evidence and policy checks"]
    Analytics --> Gate
    Gate -->|Insufficient evidence or policy denial| Abstain["Abstain with a reason"]
    Gate -->|Consequential proposal| Approval["Human approval"]
    Approval -->|Approved and revalidated| Tools["Allowlisted MCP tools"]
    Tools --> Systems["Authorized ERP or CRM systems"]
    Workflow --> Audit["Durable business audit"]
    Tools --> Audit
```

The [V2 flagship architecture plan](docs/architecture/EDIP_V2_FLAGSHIP_ARCHITECTURE_PLAN.md)
sets the capability boundaries. Its evidence path calls for source approval,
tenant filtering, provenance, freshness, citation checks, and abstention.
Internal facts and external evidence keep separate provenance for benchmarking.
The [SAP read-only inventory pilot ADR](docs/architecture/ADR_SAP_READ_ONLY_INVENTORY_PILOT.md)
proposes a feasibility path. Tenant access, integration, stock semantics, and
reconciliation require separate verification.

## Forecasting and uncertainty

| Method | Scope |
| --- | --- |
| Point forecasts | Time-Aware LightGBM forecasts observed store-item demand over horizons 1–16. Features are bounded by what was available at the forecast origin. |
| Temporal evaluation | Four expanding-window pre-holdout folds use separate fits. The protected final holdout spans July 31–August 15, 2017. |
| Offline intervals | The evaluator uses globally pooled residuals from eligible earlier folds, applies the 5th and 95th percentile offsets for nominal 90% intervals, and clips bounds at zero. Fold 1 provides calibration only. |
| Interval reporting | The evaluator reports Prediction Interval Coverage Probability and Mean Prediction Interval Width together in three views. It pools rows across folds 2–4 for the overall result and reports separately by evaluated fold and by horizon 1–16. |

Issue #128 documents synthetic validation of the interval implementation.
Real-data interval coverage and width for that issue remain unmeasured. Nominal
coverage describes the method's chosen level. The approach has limited temporal
replication, relies on earlier residuals remaining informative, and yields
row-level intervals. Inventory-risk, joint lead-time coverage, and replenishment
outcomes require their own evidence.

See the [experiment design](docs/forecasting/favorita/FAVORITA_FORECASTING_EXPERIMENT_DESIGN.md),
[temporal design](docs/forecasting/favorita/FAVORITA_TEMPORAL_VALIDATION_DESIGN.md),
[temporal contract](docs/forecasting/favorita/FAVORITA_TEMPORAL_VALIDATION_CONTRACT.md),
[metric contract](docs/forecasting/favorita/FAVORITA_FORECASTING_EVALUATION_METRICS.md),
and [uncertainty methodology](docs/forecasting/favorita/FAVORITA_FORECAST_UNCERTAINTY.md).

## Security, data, and human oversight

- **Data governance.** Favorita competition data has restricted access and
  redistribution terms. Preserve raw data, provenance, checksums, and sealed
  evaluation evidence. Publication of downstream material follows the
  [dataset governance record](docs/governance/FAVORITA_DATASET_SOURCE_AND_GOVERNANCE.md).
- **Serving boundary.** Bundle identity and feature order are checked on load.
  The tracked AWS listener configuration limits public demonstration routes and
  restricts task ingress to the load balancer.
- **V2 authorization target.** Resolve identity, tenant scope, RBAC, and tool
  limits outside model prompts. External evidence requires an approved source
  registry and controls for provenance, freshness, licensing, and prompt
  injection. Treat retrieved content as untrusted and use deterministic checks
  for evidence sufficiency and abstention.
- **V2 execution target.** Require human approval bound to the tenant, requester,
  approver, exact action, evidence version, and expiry. Model output is advisory
  and cannot authorize irreversible actions. Allowlist ERP and CRM tools,
  restrict privileges, validate inputs against schemas, and revalidate approval
  before execution. Require idempotency, reconciliation, and redacted audit
  records. PostgreSQL business records and LangSmith diagnostic traces serve
  different operational purposes.

## AWS deployment and CI/CD

The [backend hosting ADR](docs/architecture/ADR_EDIP_MINIMUM_AWS_HOSTING.md) and
[deployment runbook](docs/deployment/EDIP_BACKEND_FIRST.md) describe the
backend-first demonstration topology. The tracked HTTPS Application Load
Balancer (ALB) permits GET and HEAD on `/health`, `/ready`, `/docs`, and
`/openapi.json`. Forecast and metrics requests through that listener are denied.
Amazon ECS on Fargate, Amazon ECR, versioned S3 model artifacts, and Amazon
CloudWatch form the deployment design. The runbook records earlier deployment
work. Current operational state requires revision-specific evidence.

[PR CI](.github/workflows/pr-gate.yml) routes application, Docker, and Terraform
checks by changed path. The
[release orchestrator](.github/workflows/release-orchestrator.yml) defines the
`main` release path with protected infrastructure and application workflows.
Model-artifact access, image publication, and live operations require the
applicable approvals. See the
[AWS migration audit](docs/audits/EDIP_AWS_CANONICAL_CLOUD_MIGRATION_AUDIT.md)
for the delivery history and limitations.

## Testing and evaluation

| Evidence | Verified boundary |
| --- | --- |
| [Forecasting baseline](docs/architecture/EDIP_V2_FLAGSHIP_ARCHITECTURE_PLAN.md#12-current-state-and-target-state-boundary) | The Contextual versus Time-Aware comparison, paired tuning, and protected final-holdout evaluation are recorded engineering evidence. The recorded selection is Time-Aware LightGBM. |
| [Real-model inference record](docs/validation/FAVORITA_REAL_MODEL_INFERENCE_VALIDATION.md) | Direct predictor, host API, and Docker predictions matched within the recorded tolerance and preserved request order for the selected bundle. This is historical serving-correctness evidence. |
| [Offline uncertainty validation](docs/forecasting/favorita/FAVORITA_FORECAST_UNCERTAINTY.md) | Synthetic cases cover temporal isolation, clipping, coverage and width arithmetic, aggregation, and artifact validation. |
| [Project audit and test records](docs/audits/) | Record individual checks and limitations. A current full-suite result, integrated decision workflow, and production readiness remain unestablished. |

## Technology stack and repository layout

| Area | Stack and entry point |
| --- | --- |
| API | Python 3.12, FastAPI, Pydantic, and Prometheus instrumentation in [app/](app/) |
| Forecasting | pandas, PyArrow, LightGBM, and Optuna in [pipelines/](pipelines/) |
| Frontend | Next.js, React, TypeScript, and Tailwind CSS in [ui/](ui/) |
| Checks and evidence | pytest in [tests/](tests/), Ruff and advisory MyPy configuration in [pyproject.toml](pyproject.toml), and engineering records in [docs/](docs/) |
| Delivery and monitoring | Docker, Terraform, GitHub Actions, Prometheus, and Grafana in [infra/](infra/), [monitoring/](monitoring/), and [.github/workflows/](.github/workflows/) |

## Local setup

### Backend

Use Python 3.12 and the
[locked development setup](CONTRIBUTING.md#contribution-guidelines).

```bash
uv --no-python-downloads sync --locked --python 3.12 --extra dev
source .venv/bin/activate
```

For a manual virtual environment, use `python -m venv .venv`, activate it,
and run `python -m pip install -e ".[dev]"`. Runtime-only installs use
`python -m pip install .`. Editable installs preserve repository-relative
pipeline paths. Installed wheels outside the checkout can use
`EDIP_FAVORITA_SOURCE_PATH`, `EDIP_ARTIFACT_ROOT`, and
`EDIP_FAVORITA_MODEL_BUNDLE_PATH` for absolute paths.

Startup requires an authorized, compatible Favorita bundle at the configured
path. Follow the [inference validation record](docs/validation/FAVORITA_REAL_MODEL_INFERENCE_VALIDATION.md)
and project rules for any project-model execution.

```bash
export EDIP_FAVORITA_MODEL_BUNDLE_PATH=/absolute/path/to/approved/model-bundle
uvicorn app.main:app --reload
```

Open `http://localhost:8000/docs` after startup. Installation and model
execution follow the permissions in [AGENTS.md](AGENTS.md).

### Frontend

```bash
cd ui
npm ci
npm run dev
```

Open `http://localhost:3000`. The current frontend is a development baseline.

### Development checks

From the root, the configured Python checks are `ruff check .`,
`ruff format --check .`, `mypy`, and `pytest` with appropriately scoped
selection. Full pytest can invoke model fitting and is Owner-operated.
MyPy remains advisory in CI. From `ui/`, use `npm run lint` and
`npm run build`. Select and authorize
checks according to [CONTRIBUTING.md](CONTRIBUTING.md) and
[AGENTS.md](AGENTS.md).

## Current limitations

- Phase 1 acceptance requires evidence for one supported Python runtime,
  reconciled dependencies, clean application and LangGraph imports, full pytest
  collection, controlled PostgreSQL initialization, deterministic fixtures, and
  API container startup with health and readiness smoke checks.
- Governed RAG, live Pinecone or model-provider retrieval, approved external
  evidence, LangGraph orchestration, deterministic execution gates, and durable
  human approval are V2 targets. SAP and MCP operational access remain unverified.
- Test, CI, monitoring, Kubernetes, and Terraform assets vary in maturity.
  Integrated enterprise operation, live service availability, and production
  model promotion require separate evidence and approvals.
- Public release requires completion and independent verification of the
  [legacy licensing exposure remediation](https://github.com/chathuranga-sudusinghe/vora-agentic-decision-intelligence-platform/issues/156).

## Roadmap

| Phase | Delivery |
| --- | --- |
| 0–1 | Preserve the completed baseline audit and cleanup. Complete acceptance of the local engineering baseline. |
| 2–3 | Establish governed evidence ingestion and retrieval. Extend validated forecasting toward uncertainty-aware inventory risk. |
| 4–5 | Implement stateful workflows and deterministic safety, then durable approval and bounded execution. |
| 6 | Validate evaluation, reliability, security, and AWS operations. |

The initial architecture is a capability-oriented FastAPI modular monolith.
Online retrieval and workflows will use capability modules as their contracts
stabilize. Kafka and Airflow require a demonstrated operational need.
Kubernetes remains optional engineering evidence. See the
[phased architecture plan](docs/architecture/EDIP_V2_FLAGSHIP_ARCHITECTURE_PLAN.md).

## Documentation

- [Engineering delivery workflow](docs/governance/EDIP_ENGINEERING_DELIVERY_WORKFLOW.md)
- [V2 flagship architecture and acceptance gates](docs/architecture/EDIP_V2_FLAGSHIP_ARCHITECTURE_PLAN.md)
- [Favorita dataset governance](docs/governance/FAVORITA_DATASET_SOURCE_AND_GOVERNANCE.md)
- [Forecasting and uncertainty contracts](docs/forecasting/favorita/)
- [Architecture decisions](docs/architecture/) and [engineering audits](docs/audits/)
- [Project reference register](docs/references.md)

The [Enterprise AI/ML Engineering Framework](https://github.com/chathuranga-sudusinghe/enterprise-ai-ml-engineering-framework)
provides the evidence lifecycle from problem definition through maintenance.
The [delivery workflow](docs/governance/EDIP_ENGINEERING_DELIVERY_WORKFLOW.md)
records decisions, approval boundaries, validation, and outcomes.

## AI Usage

AI-assisted development may support drafting, review, tests, and documentation.
Technical correctness, security, evidence quality, licensing, and acceptance
remain subject to human verification under [AGENTS.md](AGENTS.md).

## About Vora

Vora is an independent engineering portfolio brand created by Chathuranga Sudusinghe, focusing on applied AI, machine learning, and production-oriented software engineering.

Vora is not a registered company or commercial entity. Business environments and organizational scenarios represented in its projects are simulated for engineering and demonstration purposes.

The underlying software systems are real engineering implementations designed with production-oriented architecture, security, testing, scalability, maintainability, and cloud deployment practices.

## Contributing

Work starts from an approved issue and integrates through `dev` using a focused
branch. Separately approved stable release checkpoints target `main`.
Architecture-significant decisions require an ADR, validation evidence, and
stakeholder review.

Technical feedback and bug reports are welcome. Authorized external original
contributions require a signed assignment before acceptance. See
[CONTRIBUTING.md](CONTRIBUTING.md#license-and-contribution-rights).

## License

Eligible original Vora ADIP material in revisions carrying the
[Proprietary Software License — All Rights Reserved](LICENSE) is governed by
that license. Vora ADIP is intended for public technical inspection and
engineering evaluation under applicable law and GitHub's Terms of Service
when public access is enabled. Separately licensed material remains subject
to its own terms and notices. The
[Favorita dataset governance record](docs/governance/FAVORITA_DATASET_SOURCE_AND_GOVERNANCE.md)
governs use of the third-party dataset.

Vora ADIP is designated sole-owned for eligible original material based on
the recorded rights confirmation.
Before acceptance, new external original contributions require a written
assignment of the applicable copyright economic rights to Chathuranga
Sudusinghe, signed by both parties. See
[CONTRIBUTING.md](CONTRIBUTING.md#license-and-contribution-rights).
