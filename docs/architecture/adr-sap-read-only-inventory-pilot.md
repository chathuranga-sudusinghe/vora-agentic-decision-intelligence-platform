# ADR: SAP S/4HANA read-only inventory exception pilot

- Status: proposed for review, 2026-12-06.
- Work item: [GitHub issue #147](https://github.com/chathuranga-sudusinghe/vora-agentic-decision-intelligence-platform/issues/147).
- Review checkpoint: before fixture implementation or the first use of SAP data, whichever is earlier.
- Approval: the feasibility assessment is in scope. This proposed design, any implementation, and any SAP data access require separate decisions.

## Context and proposed decision

Vora ADIP needs to establish whether a planner can verify and review an inventory
exception against ERP evidence. The [planner MVP architecture](v1.0.0-planner-mvp-architecture.md)
proposes deterministic evaluation of stock evidence and treats SAP as an optional
source subject to feasibility and approval. The existing Favorita forecast
evaluates retail sales and supplies no SAP on-hand stock evidence.
Preserve the [Favorita data and evaluation boundaries](../governance/FAVORITA_DATASET_SOURCE_AND_GOVERNANCE.md).

Start with one decision: **which materials should an inventory planner review
because their verified unrestricted-use on-hand stock is below a configured
minimum?** Limit the first exercise to one planner role, one plant, an explicit
storage-location allowlist, and three synthetic materials. Use `PILOT-01`, storage
locations `A01` and `A02`, and `MAT-A`, `MAT-B`, and `MAT-C` as fixture identifiers.
A later sponsor must select the actual equivalents and approve the stock policy.

The output is a review queue with the observed quantity, the minimum, the stock
scope, and the evidence age. The planner decides whether to investigate in SAP.
The minimum is an approved policy input, independent of the stock extract.
Expected receipts, demand, forecasts, safety-stock calculation, procurement
quantities, and allocations are outside the first decision. The result describes
eligible on-hand stock relative to a floor. It does not measure projected shortage
or availability to promise.

## ERP-independent read contract

Start with a typed read interface for stock-position snapshots. A fixture reader,
an authorized report import, and a future ERP adapter should return the same
normalized values and outcome reasons. Keep SAP-specific field names, codes,
pagination, and status translation in the adapter or importer.

| Record | Required information |
| --- | --- |
| Scope | Tenant, source system, plant, authorized material and storage-location allowlists, and mapping version. Scope comes from the authorized request and approved configuration. |
| Stock line | Material ID, plant, location, normalized stock status, exact decimal quantity, base unit, and stable source-line identity. Preserve the source's full identity when it splits stock by batch or other keys, so distinct lines can be reconciled and summed once. |
| Snapshot | Source and snapshot ID, effective timestamp with timezone and evidence of how it was established, capture and ingestion timestamps, requested coverage, complete or incomplete status, and per-material missing or explicitly confirmed-zero state. Effective time may be unknown in an input, but is required to evaluate an exception. |
| Minimum | Versioned, authorized minimum for the material and scope, in the same base unit, with effective dates. |
| Result | `review_required`, `no_exception`, or `abstain`, with typed reason, scope, snapshot and policy IDs, evaluated time, eligible quantity and minimum when reliable, and evidence links. |

1. Verify tenant, plant, material, and location scope before using any stock
   lines. If an out-of-scope row arrives, reject the entire batch, stop the reader
   for review, and return an abstention without exposing the out-of-scope data.
   Audit the scope violation with redacted details.
2. Require complete coverage and calculate age as `evaluated_at - effective_at`
   after normalizing both timestamps to UTC. For the fixture rule, the bounds are
   inclusive: zero through 30 minutes. Abstain on unknown or future effective
   time or age above the limit. The 30-minute limit is a proposed fixture value.
3. Sum unrestricted-use quantities across the approved locations. Exclude blocked,
   quality-inspection, in-transit, and special stock. Count identical repetitions
   of a complete source-line identity once. Sum distinct batches. Abstain on
   conflicting repetitions, mismatched base units, missing policy, or uncertain
   stock semantics. No unit conversion is in scope. An eligible negative quantity
   is an anomaly for this pilot: abstain and escalate rather than clamp it to zero
   or silently net it against another location.
4. Treat a zero as valid only when evidence explicitly establishes it for the full
   eligible scope. An empty query, missing page, excluded-only response, or
   incomplete coverage is insufficient. For eligible, verified quantities, flag
   only when the total is strictly below the minimum in the same base unit.

## SAP candidate and reconciliation

- **Reference report:** SAP Fiori [Stock – Multiple Materials (`F1595`)](https://help.sap.com/docs/s4hana-cloud-best-practices/core-inventory-management-bmc-ch/stock-overview-multiple-materials?locale=en-US&state=PRODUCTION&version=2608).
  Set the reporting date explicitly and record it separately from export time,
  report identity, filters, and units. SAP documents a future reporting date
  when the date filter is left unset. A reporting date plus export time still
  does not establish a precise effective timestamp. Use date-only evidence for
  a separately aligned historical reconciliation. Abstain from the exception if
  the source's effective time cannot be independently verified.
  Accept a report zero only when an explicit zero total covers the approved scope
  or explicit location-level zeros cover every eligible location. Missing rows
  stay unknown. [SAP KBA 3012623](https://userapps.support.sap.com/sap/support/knowledge/en/3012623)
- **Candidate published read API:** SAP [Material Stock operations](https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/dfc5b3e292874297843ed6cfb08eb83a.html),
  [`API_MATERIAL_STOCK_SRV`](https://api.sap.com/api/API_MATERIAL_STOCK_SRV/overview),
  using `A_MaterialStock` and the relevant
  `A_MatlStkInAcctMod` stock detail. Map `Material`, `Plant`, `StorageLocation`,
  `InventoryStockType`, `InventorySpecialStockType`, `MaterialBaseUnit`, and
  `MatlWrhsStkQtyInMatlBaseUnit` into the normalized contract. Verify the full
  entity key from the selected tenant's `$metadata`, including applicable
  `Batch`, supplier, customer, WBS, and sales document and item identifiers.
  Confirm stock-code mapping, special-stock exclusion, and paging semantics.
  Accept effective time only under a documented rule confirmed for the release
  and tenant. API response time or an assumption about concurrent postings is
  insufficient. An explicit zero still requires full eligible coverage. Treat an
  empty result as unknown unless documentation and a tenant check prove that a
  complete response for that exact scope represents zero. Failure to establish
  reliable time or zero semantics limits the adapter to evidence it can prove.
- **Candidate communication scenario:** `SAP_COM_0164` (Material Stock
  Integration). Confirm release support, the actual tenant communication
  arrangement, inbound endpoint, supported authentication and rotation options,
  and effective read authorization with the SAP system owner. SAP's documented
  scenario is a discovery lead rather than tenant evidence.
  [SAP scenario reference](https://help.sap.com/doc/f5827fa384ea406b9ac666bb7bb85833/SHIP/en-US/SAP_RP_MGMT_ADMIN_PDF_EN.pdf#page=33),
  [communication arrangement guidance](https://help.sap.com/docs/SAP_S4HANA_CLOUD/0f69f8fb28ac4bf48d2b57b9637e81fa/a0771f6765f54e1c8193ad8582a32edb.html)

Reconcile by material and plant after applying identical storage-location and
stock-status filters and matching base units. Compare exact decimal totals at
the report's documented precision. Reconcile a current API snapshot only to a
comparable report snapshot. If the report has a different effective time, isolate
intervening postings with approved evidence or capture both again. Mark the result
incomparable when that alignment cannot be established. Review discrepancies at
the source-line level before interpreting differences as real exceptions.

### SAP source verification

Public documentation was checked on **2026-12-06**. Verification of a public
source does not establish the selected tenant's configuration or entitlement.

| Source and section | Release or version | Verification and limit |
| --- | --- | --- |
| F1595, Stock Overview for Multiple Materials, and KBA 3012623, Cause and Resolution | Public Edition Best Practices 2608 and Public Edition KBA | Indexed SAP guidance identifies the app. The KBA was readable and confirms the reporting-date behavior. Effective-time and zero-row semantics remain tenant-unverified. |
| Material Stock, Operations and material detail entity | Public Edition 2608 documentation listing | Indexed SAP operations and stock-detail descriptions support the candidate entities and fields. Exact keys, stock codes, effective time, zero-row behavior, and paging remain tenant-unverified. |
| SAP Returnable Packaging Management administration guide, communication arrangements, and Public Edition communication arrangement guidance | Administration guide 2025-09 and Public Edition guidance | The published guide associates `SAP_COM_0164` with the service. Effective credentials, access, and arrangement remain tenant-unverified. |
| SAP API Policy, §§1.1, 2.1, 2.2.1(b), and 2.2.2 | v.4.2026a, retrieved from the current policy URL | PDF text verified. Documented use, quotas, and restrictions on AI-driven sequences and systematic extraction apply to the feasibility gate. The intended use is unverified. |
| SAP Business Accelerator Hub, Trying Out APIs | Living documentation | Indexed guidance identifies sandbox and licensing boundaries. The tenant license and permitted operating path are unverified. |

## Alternatives and effort

Effort estimates are planning assumptions for one plant and a small allowlist.
They exclude access procurement, security review, and organizational lead time.

| Path | What it establishes | Indicative effort and dependencies |
| --- | --- | --- |
| Existing SAP planner workflow | Baseline decisions and review effort in F1595 and the current planner process. | No Vora ADIP build. A planner and existing SAP access are needed for a measured baseline. |
| Synthetic fixtures | Contract, deterministic calculations, and abstention behavior. | Roughly half to one engineer-day for a later fixture implementation and review. No external service cost assumed. |
| Authorized F1595 export | First real comparison of stock scope, units, missing rows, and report totals. | Roughly one to three engineer-days after access and schema agreement, plus planner and SAP admin time. Entitlement and data-handling costs are unverified. |
| Read-only SAP nonproduction adapter | Tenant authorization, allowed API behavior, freshness, paging, reconciliation, and operational cost. | Several engineer-days for a bounded prototype after tenant provisioning, plus SAP admin and security review. License, gateway, and AWS costs remain unverified. |
| SAP-endorsed extraction service | A documented alternative if direct reads or exports cannot support an authorized recurring feed. | Reassess only after identifying a service expressly intended for the use case and confirming entitlement, limits, and cost. No service selected. |

F1595 is preferred over a material coverage or MRP report because the first
decision compares on-hand stock. Receipts and requirements belong to a later
decision. A catalog sandbox can help inspect fields if separately
authorized, but cannot establish tenant permissions, licensed use, or business
reconciliation. [SAP Business Accelerator Hub trial and licensing guidance](https://help.sap.com/docs/business-accelerator-hub/sap-business-accelerator-hub/trying-out-apis)

## Security, access, and operations gates

- Identify a named planner and SAP system owner. Confirm the tenant, edition,
  release, documented business use, license, supported communication scenario,
  API limits, and approved data-handling and retention policy.
- Confirm that the SAP technical identity cannot write and is limited to the
  approved scope. Enforce tenant, plant, material, and storage-location scope
  server-side before returning records. If the effective SAP permission is
  broader than the pilot, require an explicitly accepted isolation design or
  use an approved export. Keep credentials and unnecessary business fields out
  of fixtures, Git, model prompts, and logs.
- SAP's API Policy §§1.1, 2.1, 2.2.1(b), and 2.2.2 define documented use and
  API limits and restrict certain AI-driven API sequences and systematic or
  large-scale data extraction outside expressly intended pathways. Confirm
  permitted use, extraction frequency, quotas, and any required SAP-endorsed
  pathway first. Neither a read-only pilot nor an MCP wrapper establishes
  permission. [SAP API Policy](https://help.sap.com/doc/sap-api-policy/latest/en-US/API_Policy_latest.pdf)
- If approved later, record sanitized source IDs, snapshot age, request outcomes,
  coverage failures, and reconciliation discrepancies. Keep tenant connectivity
  in approved nonproduction infrastructure. Stop the reader if scope is violated
  or data handling changes. Withdraw its access and follow approved retention or
  disposal procedures for exported copies.

## Synthetic walkthrough and go/no-go criteria

For this walkthrough, the minimum is 10 EA and the proposed maximum age is
30 minutes. Each case has authorized scope, complete coverage, and fresh
evidence unless stated otherwise. Checked by walkthrough on 2026-12-06.
No adapter or SAP call ran.

| Fixture | Expected outcome and reason |
| --- | --- |
| `MAT-A` has 4 EA and 2 EA unrestricted at the two locations, plus 50 EA blocked. Fresh and complete. | `review_required`, eligible total is 6 EA. |
| `MAT-B` has 10 EA unrestricted, fresh and complete. | `no_exception`, equality does not trigger a review. |
| `MAT-C` has confirmed zero for the full eligible scope. | `review_required`, eligible total is 0 EA. |
| `MAT-C` is missing and the source does not confirm zero. | `abstain`, evidence is missing. |
| `MAT-C` has only excluded stock rows and no confirmed eligible zero. | `abstain`, excluded rows are insufficient evidence of zero. |
| `MAT-A` has 6 eligible EA exactly 30 minutes after the verified effective time. | `review_required`, the snapshot is still fresh. |
| `MAT-A` has a 31-minute-old snapshot, an unknown or future effective time, or an incomplete result. | `abstain`, freshness or coverage is insufficient. |
| `MAT-A` has an identical repeat of a 4 EA line plus a distinct 2 EA batch at the same location. | `review_required`, the total is 6 EA after counting the repeated line once. |
| `MAT-A` has incompatible units or duplicate source identities with conflicting quantities. | `abstain`, stock evidence cannot be reconciled. |
| `MAT-B` has 10 EA, but the approved minimum is missing. | `abstain`, the policy is missing. |
| The batch includes a `MAT-A` row for unauthorized location `A03`. | Reject the batch, stop the reader for review, and return `abstain` without disclosing the row. |
| `MAT-A` has an eligible quantity of −1 EA at an approved location. | `abstain` and escalate the negative-stock anomaly. |

### Trial measurement and coverage gate

For an authorized trial, predeclare a nonempty cohort of exactly three materials
and one reference observation per material. Keep all three in the reconciliation
denominator. Report matched, mismatched, and incomparable observations separately
with reasons. Require **all three predeclared observations to be comparable and
match** at the agreed precision before considering a live adapter. Explain and
rerun any incomparable or mismatched observation before proceeding. Require
correct abstention on stale or incomplete fixture cases and zero scope leaks.

For effort, have the pilot coordinator time the same planner reviewing the same
three cases through the existing SAP flow and the proposed Vora ADIP review output
using equivalent, approved evidence. Agree the order before the trial and record
it as a possible learning effect. Start timing when the planner opens the case
and stop when its disposition and evidence are recorded. Record elapsed time,
disposition, agreement, and corrections for each case. Report the three paired
times and agreement count descriptively. Agree effort, agreement, and cost
thresholds before the trial. A single planner and three cases provide directional
evidence only.

## Recommendation and next scope

Proceed first with synthetic fixtures after the planner decision, policy owner,
and expected outcomes are accepted. A separately approved F1595 export is the
preferred first real reconciliation. Entry evidence for that next step includes
fixture results, a named sponsor and planner, data-use and retention approval,
aligned report scope and timing, and the predeclared trial criteria. Defer a
live read adapter until all three observations reconcile and the access, license,
effective-time, zero-evidence, and API-policy gates are met. Stop or defer if
evidence cannot be reconciled, access remains unavailable, scope is violated,
or the workflow fails the agreed planner-value or cost criteria.

This proposal supersedes no ADR. It introduces no migration, dependencies,
deployments, SAP calls, ERP writes, or model work. Any fixture, export, or adapter
implementation should be scoped and approved through a follow-up issue before
implementation. The public Vora ADIP demo and existing forecasting evidence remain
outside the pilot scope.
