# Architecture and design decisions

| Record | Status and scope |
| --- | --- |
| [v1.0.0 planner MVP architecture and transition](v1.0.0-planner-mvp-architecture.md) | Proposed under #161. Defines the first flagship release and its decision gates. |
| [Post-MVP roadmap](post-mvp-roadmap.md) | Candidate capability directions and their evidence prerequisites. |
| [Minimum AWS backend hosting](adr-minimum-aws-hosting.md) | Accepted design for the bounded backend demonstration. The ADR and runbook identify the scope of historical validation. |
| [SAP read-only inventory exception pilot](adr-sap-read-only-inventory-pilot.md) | Proposed 2026-12-06. Defines feasibility and source admission criteria. Implementation and access remain separately gated. |

## Former architecture plan

Issue #161 retires the former plan from the active tree. The proposed
release-specific design and post-MVP roadmap are the successor navigation.
The [original plan at `67d2f2d`](https://github.com/chathuranga-sudusinghe/vora-agentic-decision-intelligence-platform/blob/67d2f2d12e8a0723e5e74e435987145d7c349baf/docs/architecture/ADIP_V2_FLAGSHIP_ARCHITECTURE_PLAN.md)
preserves its approved target, original rationale, historical evidence, and
recorded limitations. Acceptance of the release-specific design is a separate
decision.

| Original sections | Current destination or historical disposition |
| --- | --- |
| §§1–4, authority, vision, lifecycle, and principles | [Engineering delivery workflow](../governance/engineering-delivery-workflow.md) and [MVP decision and boundaries](v1.0.0-planner-mvp-architecture.md#planner-decision-and-scope). Original principles remain in the pinned plan. |
| §§5–6, modular monolith, frontend, and API | [System boundaries and ownership](v1.0.0-planner-mvp-architecture.md#system-boundaries-and-ownership) and [first backend contract](v1.0.0-planner-mvp-architecture.md#first-backend-contract). |
| §§7.1–7.6, analytics, retrieval, workflows, approval, and MCP | [MVP planner scope](v1.0.0-planner-mvp-architecture.md#planner-decision-and-scope) and [post-MVP roadmap](post-mvp-roadmap.md). The forecasting evidence and read-only SAP ADR retain their separate scope. |
| §8, data, state, and artifact ownership | [MVP ownership boundaries](v1.0.0-planner-mvp-architecture.md#system-boundaries-and-ownership) and [post-MVP ownership boundaries](post-mvp-roadmap.md#post-mvp-ownership-boundaries). |
| §§9–10, AWS, delivery, security, and observability | [MVP evidence and environment](v1.0.0-planner-mvp-architecture.md#evidence-and-representative-environment), [backend demonstration runbook](../deployment/ADIP_BACKEND_FIRST.md), and [operational expansion](post-mvp-roadmap.md#operational-expansion-and-compatibility). |
| §§11–12, verification, baseline, and identity migration follow-ups | [MVP acceptance](v1.0.0-planner-mvp-architecture.md#acceptance-and-sequencing), [inherited components](v1.0.0-planner-mvp-architecture.md#inherited-components-and-recovery), and [legacy identifier migration record](post-mvp-roadmap.md#legacy-identifier-migration). The pinned plan retains historical forecasting findings. |
| §§13–14, historical transition and open decisions | The pinned plan retains EDIP history and the decisions open at that snapshot. [MVP decision gates](v1.0.0-planner-mvp-architecture.md#open-decisions-and-gates) and the [roadmap](post-mvp-roadmap.md) track the current proposals. |
