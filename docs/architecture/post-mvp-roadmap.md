# Vora ADIP post-MVP roadmap

This roadmap records capability directions to evaluate after the first
flagship release. The [v1.0.0 planner architecture](v1.0.0-planner-mvp-architecture.md)
defines the proposed release scope and its acceptance gates. Later work requires
a scoped issue, a decision about intended use, and separate approval under the
[engineering delivery workflow](../governance/engineering-delivery-workflow.md).
Delivery order depends on workflow evidence, input readiness, and operational
constraints. Release versions are assigned through release planning.

## Forecasting and inventory decisions

Evaluate whether approved demand forecasts and uncertainty improve a defined
planner decision. Carry forward the governed Favorita contracts and original
[forecasting evidence](../forecasting/favorita/favorita-forecasting-experiment-design.md).
Verify population, feature, horizon, and artifact compatibility before relying
on forecast context. The [offline uncertainty contract](../forecasting/favorita/FAVORITA_FORECAST_UNCERTAINTY.md)
requires separately authorized empirical evaluation before any coverage or
interval-width claim is used. Preserve the protected temporal evidence.

Scope projected inventory risk separately from on-hand exception triage.
Identify evidence for stock, expected receipts, lead times, service targets,
and forecast uncertainty. Define deterministic risk calculations and compare
their outcomes with a credible planning baseline. Specify which decisions are
supported and how the planner can resolve an abstention.

## Governed retrieval and external evidence

Select corpora for specific planner questions. Require approved source rights,
authority, ownership, tenant and document permissions, and freshness. Version
documents, chunks, embeddings, indexes, and namespaces. Define deletion and
re-indexing controls. Verify source relevance and access separately from
grounding, citation, and abstention. Evaluate stale, conflicting, inaccessible,
and untrusted content.

Assess semantic retrieval and generated explanations against the structured
evidence baseline. The prior design proposed Pinecone for semantic retrieval.
Language-model provider and model selection remain deferred decisions. Evaluate
index and model versions, data handling, quality, safety, cost, and replacement
options before provider commitment. Source authority,
access decisions, and audit records belong to the governed application and
source systems.

External benchmarking needs an approved registry of sources, permitted uses,
freshness, units, geography, and retrieval methods. Document normalization,
comparability, coverage, and uncertainty before interpreting a comparison.

## Orchestration, approvals, and enterprise integrations

Evaluate LangGraph or an equivalent orchestrator when the workflow needs
bounded, durable transitions across evidence acquisition, analytics, policy,
human review, or execution. Specify inputs, outputs, time limits, retries,
terminal outcomes, and recovery for each transition. Revalidate identity,
evidence, policy, and approval when resuming a consequential workflow.

For any proposed external action, enforce tool and target allowlists outside
model prompts. Bind approval to the requester, authorized approver, tenant,
target, exact payload, evidence version, and expiry. Check eligibility again
at execution. Require idempotency, reconciliation, and a durable redacted
audit trail. Preserve the distinction between operational traces and business
records. These action capabilities require their own review and approval.

Continue SAP feasibility through the [read-only pilot ADR](adr-sap-read-only-inventory-pilot.md)
when an authorized sponsor, source, and intended use are available. Consider MCP
where an approved tool and client/server interoperability need justify it. A
selected integration needs versioned contracts, scoped credentials, explicit
permissions, failure handling, and an evaluated fallback.

## Operational expansion and compatibility

For later production expansion, evaluate separate frontend and backend images
and services, controlled routing, versioned S3 artifact storage, durable state,
secret management, narrowly scoped OIDC and workload identities, and CloudWatch
telemetry. AWS is the canonical cloud target. Select topology and service
versions through an approved design and verify capacity, retention, backup,
restore, health signals, alerts, and confirmed rollback objectives. Assign
incident ownership and define service objectives before operational acceptance.
The [backend demonstration ADR](adr-minimum-aws-hosting.md) and [deployment runbook](../deployment/ADIP_BACKEND_FIRST.md)
cover the earlier bounded hosting design and evidence. Any cloud work required for
`v1.0.0` follows the gates in its own architecture record.

Before changing legacy runtime, package, environment, metrics, workflow, or
infrastructure identifiers, inventory their consumers and design compatibility
and rollback. Track changes needed for `v1.0.0` under its release scope and
schedule other migrations separately. Consider service decomposition only when
independent scaling, security, reliability, or ownership requirements justify it.
Apply the same operational-need test to Kafka or Airflow. Kubernetes remains
an optional engineering validation path.

### Post-MVP ownership boundaries

| Capability | Proposed ownership boundary |
| --- | --- |
| Durable workflow and audit state | PostgreSQL or the approved transactional store owns structured workflow, approvals, execution, and decision records. |
| Semantic search | A selected vector index owns retrieval representations. Data owners and the application retain source authority, access decisions, and audit records. |
| Artifact delivery | Versioned S3 storage holds large governed artifacts and manifests. The application retains authorization and transaction state. |
| Secrets and telemetry | AWS Secrets Manager holds secret references and credentials where adopted. CloudWatch holds operating signals. Authoritative business and approval records remain in the durable application store. |

### Legacy identifier migration

The [earlier consumer inventory](https://github.com/chathuranga-sudusinghe/vora-agentic-decision-intelligence-platform/blob/67d2f2d12e8a0723e5e74e435987145d7c349baf/docs/architecture/ADIP_V2_FLAGSHIP_ARCHITECTURE_PLAN.md#identity-migration-follow-ups)
identifies concrete compatibility risks. Recheck the affected paths before
changing the API and runtime names, distribution and environment variables,
monitoring metric consumers, CI names and required checks, or infrastructure
identifiers and OIDC trust subjects. Each approved migration needs compatible
consumer updates and an explicit recovery path. Issue #161 tracks the Python
distribution rename as a separate packaging increment.

## Historical design and evidence

The [architecture plan at the #161 baseline](https://github.com/chathuranga-sudusinghe/vora-agentic-decision-intelligence-platform/blob/67d2f2d12e8a0723e5e74e435987145d7c349baf/docs/architecture/ADIP_V2_FLAGSHIP_ARCHITECTURE_PLAN.md)
preserves the original broader design, the EDIP transition history, historical
forecasting findings, and the delivery assumptions recorded at that revision.
Use the [reference register](../references.md) to verify applicable primary
sources when a roadmap item becomes a material engineering decision.
