# Vora ADIP documentation

| Area | Start here |
| --- | --- |
| First flagship release | [v1.0.0 planner architecture](architecture/v1.0.0-planner-mvp-architecture.md) and [architecture decisions](architecture/README.md) |
| Future capabilities | [Post-MVP roadmap](architecture/post-mvp-roadmap.md) |
| Deployment and CI | [Backend demonstration runbook](deployment/ADIP_BACKEND_FIRST.md) and [PR CI and release routing](deployment/pr-ci.md) |
| Forecasting | [Favorita experiment design](forecasting/favorita/favorita-forecasting-experiment-design.md), [temporal validation contract](forecasting/favorita/favorita-temporal-validation-contract.md), and [uncertainty](forecasting/favorita/FAVORITA_FORECAST_UNCERTAINTY.md) |
| Validation | [Serving evidence](validation/FAVORITA_REAL_MODEL_INFERENCE_VALIDATION.md), [local Docker serving](validation/FAVORITA_DOCKER_LOCAL_SERVING.md), and [packaging validation](validation/python-packaging.md) |
| Governance and sources | [Engineering delivery workflow](governance/engineering-delivery-workflow.md), [Favorita dataset governance](governance/FAVORITA_DATASET_SOURCE_AND_GOVERNANCE.md), and [reference register](references.md) |
| Historical audits | [Audit index](audits/README.md) |

## Document status

- **Current guidance** describes applicable project rules or supported contracts.
- **Proposed design** records decisions or options awaiting review and approval.
- **Historical evidence** describes an identified snapshot or validation run.

## Path map for Issue #161

| Previous path or working-tree draft name | Destination in this layout |
| --- | --- |
| Working-tree draft `docs/architecture/ADIP_V1_0_0_PLANNER_MVP_ARCHITECTURE.md` | [architecture/v1.0.0-planner-mvp-architecture.md](architecture/v1.0.0-planner-mvp-architecture.md) |
| Working-tree draft `docs/architecture/ADIP_POST_MVP_ROADMAP.md` | [architecture/post-mvp-roadmap.md](architecture/post-mvp-roadmap.md) |
| `docs/architecture/ADR_ADIP_MINIMUM_AWS_HOSTING.md` | [architecture/adr-minimum-aws-hosting.md](architecture/adr-minimum-aws-hosting.md) |
| `docs/architecture/ADR_SAP_READ_ONLY_INVENTORY_PILOT.md` | [architecture/adr-sap-read-only-inventory-pilot.md](architecture/adr-sap-read-only-inventory-pilot.md) |
| `docs/PR_CI.md` | [deployment/pr-ci.md](deployment/pr-ci.md) |
| `docs/PYTHON_PACKAGING.md` | [validation/python-packaging.md](validation/python-packaging.md) |
| `docs/governance/ADIP_ENGINEERING_DELIVERY_WORKFLOW.md` | [governance/engineering-delivery-workflow.md](governance/engineering-delivery-workflow.md) |
| `docs/forecasting/favorita/FAVORITA_FORECASTING_EVALUATION_METRICS.md` | [forecasting/favorita/favorita-forecasting-evaluation-metrics.md](forecasting/favorita/favorita-forecasting-evaluation-metrics.md) |
| `docs/forecasting/favorita/FAVORITA_FORECASTING_EXPERIMENT_DESIGN.md` | [forecasting/favorita/favorita-forecasting-experiment-design.md](forecasting/favorita/favorita-forecasting-experiment-design.md) |
| `docs/forecasting/favorita/FAVORITA_TEMPORAL_VALIDATION_CONTRACT.md` | [forecasting/favorita/favorita-temporal-validation-contract.md](forecasting/favorita/favorita-temporal-validation-contract.md) |
| `docs/forecasting/favorita/FAVORITA_TEMPORAL_VALIDATION_DESIGN.md` | [forecasting/favorita/favorita-temporal-validation-design.md](forecasting/favorita/favorita-temporal-validation-design.md) |
| `docs/architecture/ADIP_V2_FLAGSHIP_ARCHITECTURE_PLAN.md` | Retired from the active tree. See the [section disposition](architecture/README.md#former-architecture-plan) and [pinned original](https://github.com/chathuranga-sudusinghe/vora-agentic-decision-intelligence-platform/blob/67d2f2d12e8a0723e5e74e435987145d7c349baf/docs/architecture/ADIP_V2_FLAGSHIP_ARCHITECTURE_PLAN.md). |

Use lowercase kebab-case for project-specific documentation. Conventional
`README.md` filenames and existing root governance filenames retain their
roles. Keep audit and serving-validation paths stable for dated evidence and
path-and-line citations. Keep the existing deployment runbook path used by the
AWS Terraform README. Keep the agent governance adoption, Favorita dataset
governance, and forecast uncertainty paths that `AGENTS.md` references.
Historical paths within dated evidence retain their
original meaning. [Documentation navigation sources](references.md#documentation-paths-and-historical-citations)
