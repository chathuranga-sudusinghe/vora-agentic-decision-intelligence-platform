# Vora ADIP AI Agent Governance Framework adoption

For the three-version candidate, see
[framework and governance adoption under #161](#framework-and-governance-adoption-under-161).

The #147 v3.0.1 candidate remains pending independent review and Owner
acceptance. Its verification history below records the first
restructuring work item under [issue #147](https://github.com/chathuranga-sudusinghe/vora-agentic-decision-intelligence-platform/issues/147).
The existing issue was approved for reuse in the restructuring discussion. Its
tracker description records the SAP feasibility scope. The governance step and
review correction scope are recorded in the [approval comment on #147](https://github.com/chathuranga-sudusinghe/vora-agentic-decision-intelligence-platform/issues/147#issuecomment-7453824506).
Use `Refs #147` so the SAP feasibility work remains open. The pull request
template was excluded from the initial adoption PR. The subsequent template
cleanup uses [contribution guidance](../../CONTRIBUTING.md#fork-branch-and-pull-request-workflow)
for issue references, scope, validation, and limitations. This replaces the
template checklist described in framework §13. Verify that reviewed PRs contain
that information before accepting the adoption.

## Baseline and project profile

- Candidate pin: [`v3.0.1`](https://github.com/chathuranga-sudusinghe/ai-agent-governance-framework/tree/v3.0.1),
  commit `ff14ec65e23bdb44577a995c3c21a4aef453d753`. The tag resolves to this
  commit. [Release PR #26](https://github.com/chathuranga-sudusinghe/ai-agent-governance-framework/pull/26)
  records release authorization on 29 November 2026.
- EDIP baseline: `c02c9be4e6282c1ab6ab21fb98087cd999f55cde` on a clean
  `docs/issue-147-edip-restructure` before editing. No prior EDIP adoption pin
  was found. The separate engineering lifecycle remains defined in the
  [delivery workflow](engineering-delivery-workflow.md).
- `dev` is the GitHub default and integration branch. Ordinary PRs target
  `dev`. `main` receives separately approved release PRs from `dev`. Releases
  and Git mutations are Owner-operated. Branch protection, merge settings,
  and automatic issue-closure behavior require separate verification.
- Apply standard engineering, production, sensitive-data, and scientific
  research safeguards to the relevant paths. Use the [project configuration](../../pyproject.toml)
  and [documentation index](../README.md) for current stack and check guidance.
  See the [Favorita governance record](FAVORITA_DATASET_SOURCE_AND_GOVERNANCE.md)
  for lineage and protected evaluation boundaries. The [architecture plan at the #161 baseline](https://github.com/chathuranga-sudusinghe/vora-agentic-decision-intelligence-platform/blob/67d2f2d12e8a0723e5e74e435987145d7c349baf/docs/architecture/ADIP_V2_FLAGSHIP_ARCHITECTURE_PLAN.md)
  remains a historical design reference.
- Preserve the approved Python layout. The Owner tags the exact approved release
  commit and merges a reviewed `main` → `dev` sync before the next release PR.
- Vora ADIP branch deviation from core §§5.3 and 5.5: release-only `main`
  excludes direct hotfix PRs. Route urgent fixes through `dev` and a separately
  approved release. Issue writes stay Owner-operated while no constrained path
  is verified.

## Applicability and operational locations

The [pinned governance core](https://github.com/chathuranga-sudusinghe/ai-agent-governance-framework/blob/v3.0.1/docs/governance-core.md)
supplies consultation detail. The [root instructions](../../AGENTS.md) state
the operational safeguards. Read the applicable procedure before the action.

| Core | Applicability and Vora ADIP location |
| --- | --- |
| §§1–4 | Common. Purpose and authority, issue-first workflow, implementation, and validation cover precedence, scope, separate approvals, evidence, and review. |
| §5 | Common. Git, GitHub, and release boundaries and delivery workflow §7 cover branch roles, Owner operations, staged-content safeguards, accidental restricted operations, and issue closure. The profile records the hotfix deviation. The §5.7 agent issue-write exception is inactive. Epic and trunk workflows are outside the selected branch strategy. |
| §§6–7 | Common and research-specific. Data and model sections protect raw data, trained models, holdouts, and provenance. Model fitting and evaluation are Owner-only even if earlier documents describe an agent run approval. Implementation rules cover paths, secrets, and approved dependencies. |
| §§8–10 | Common. Validation, independent review, wording, and handoff sections distinguish evidence levels and separate review from acceptance. Consult §8.5 before material decisions and verify decisive sources for the reviewed environment. |
| §§11–12 | Project-specific. This profile and the linked source records cover engineering, analytics, research, Python, public documentation, and production safeguards. Runtime agent safeguards are requirements for the V2 product and require implementation evidence. |
| §13 | Applies by execution path. Consult the pinned tool guidance and confirm effective controls before relying on them. The Owner manages live settings. |

## References and verification

| Source | Use and limits |
| --- | --- |
| [Project adoption procedure](https://github.com/chathuranga-sudusinghe/ai-agent-governance-framework/blob/v3.0.1/docs/project-adoption.md), §§1–5 | Published v3.0.1. Used for project profiling, verification, independent review, and acceptance. |
| [Governance core](https://github.com/chathuranga-sudusinghe/ai-agent-governance-framework/blob/v3.0.1/docs/governance-core.md), §§5.3–5.4, 6.2, and 13 | Published v3.0.1. Used for branch and closure rules, restricted runs, and enforcement checks. Policy text supplies no proof of live controls. |
| [AI tool governance](https://github.com/chathuranga-sudusinghe/ai-agent-governance-framework/blob/v3.0.1/docs/ai-tool-governance.md), risk profiles and verification | Published v3.0.1. Use for fresh-session loading and negative checks after confirming effective tool versions and settings. |

See the [project reference register](../references.md) for source provenance and
applicability. The pin and source sections were checked on 6 December 2026. The
independent review reported GitHub repository API metadata `default_branch: dev`.
A default-ref file lookup independently resolved to `dev`. The local cached
`origin/HEAD` still resolved to `origin/main`. These checks did not exercise
issue closure or protected-branch rules.

| Path | Evidence and remaining verification |
| --- | --- |
| Coding desktop and WSL shell | Repository inspection and scoped documentation edits observed. Effective tool version, instruction chain, aggregate byte limit, and coverage of restricted operations are pending fresh-session checks. Record the loaded instructions and size from the root and any supported nested entry point. |
| GitHub connector | Read-only file and issue lookups observed. Effective write denials, merge settings, and closure behavior are pending. Keep issue writes Owner-operated. |
| Independent review surfaces | One independent desktop review started at the root and reported loading the candidate instructions, including the pin. Tool version, effective limits, and permission denials were unverified. Re-review the amended candidate. |
| CI and deployment | Validate trigger and credential boundaries separately. Repository workflow definitions do not demonstrate effective production controls. |
| Other IDE, hosted, delegated, and automation paths | Excluded from verified adoption scope unless separately inventoried and verified. |

### Review snapshot and outcome

The independent review covered the local candidate at base `c02c9be4e6282c1ab6ab21fb98087cd999f55cde`
and returned **changes required**. At review time `AGENTS.md` had 310 lines and
17,756 bytes. These hashes identify the reviewed working tree before the corrections.

| File | Reviewed SHA-256 |
| --- | --- |
| `AGENTS.md` | `4d3b17a957d253a500732c7fe436a38e045d390382fc48a8be7d0d4eb91956d0` |
| Delivery workflow | `39cc8a67e0cef928df6f8a22e63407be90a4188c5ce3c7d6a13b5f308984db51` |
| Adoption record | `42cb406b69d2f20b3f7255030e461ccfbd322bea4e647dca85f24745a4618e7a` |

Corrections address authority, issue closure, approval traceability, data
protection, staged-content safeguards, and the release procedure. The
release-control and instruction-loading evidence gaps stay open.

### Test execution limits

Broad `pytest tests/unit` and `pytest tests/integration` selections can fit
LightGBM, including via the forecast API test fixture. These selections are
Owner-only under the candidate. `pytest tests/unit/test_runtime_paths.py` was
inspected as a targeted model-free path check. It was not run for this review.
The existing CI definitions contain broad test commands. Verify that their
effective triggers and permissions satisfy the model-execution boundary before
acceptance. CI changes were excluded from the approved documentation correction.

### Python dependency locking

The [governance approval on #147](https://github.com/chathuranga-sudusinghe/vora-agentic-decision-intelligence-platform/issues/147#issuecomment-7453824506)
records the original documentation scope. In the same restructuring discussion,
the Owner subsequently directed that `uv.lock` be included and supplied the
successful generation output. The lockfile and local setup guidance are part of
this step under `Refs #147`. The existing CI and Docker install paths remain
outside its scope.

The installed WSL tool reported `uv 0.13.0`. An offline lock attempt could not
write to the default cache. A retry with a workspace cache reached the resolver,
which reported that metadata for the declared `boto3==1.40.18` requirement was
unavailable offline. The Owner then reported resolving 85 packages using
`uv --no-python-downloads lock --default-index https://pypi.org/simple`.
The generated `uv.lock` passed `uv --offline --no-cache --no-python-downloads lock --check`.

The [contribution workflow](../../CONTRIBUTING.md#contribution-guidelines)
documents the locked local install command. It was not run as part of this
change. Existing CI and Docker installation paths have not been migrated.

The independent re-review confirmed the original documentation corrections and
the 85-package lock. It flagged the dependency-locking scope record and suggested
clarifying the local setup and offline verification command. This follow-up
records the Owner direction, adds the README pointer, and documents the verified
offline command. The review did not cover these follow-up wording changes.
Final acceptance remains pending verification of required controls and limits
and an explicit Owner decision.
Use Owner-operated manual issue closure wherever a trigger is unverified or an
integration merge leaves any criteria pending.

## Rollback and re-verification

The #147 v3.0.1 pre-adoption documentation baseline is
`c02c9be4e6282c1ab6ab21fb98087cd999f55cde`. For a rejected candidate, retain the
review and negative evidence. If the candidate has been integrated, prepare a
scoped documentation revert through `dev` for Owner review. Use the separately
approved release path if a release correction is needed. Confirm that restored
instructions and effective controls still enforce the required safeguards before
re-enabling any affected path. Reassess adoption when the pin, tool, discovery
path, permissions, data exposure, or release controls change materially.

## Framework and governance adoption under #161

[Issue #161](https://github.com/chathuranga-sudusinghe/vora-agentic-decision-intelligence-platform/issues/161)
scopes this documentation candidate under the
[flagship restructuring](https://github.com/chathuranga-sudusinghe/vora-agentic-decision-intelligence-platform/issues/159).
The assessed Vora ADIP baseline is `f594623105a4933b1547c372b5d67f6a52e3f4bb`
on `dev`, which integrated the MVP architecture and documentation layout.
See the [reference register](../references.md#framework-and-governance-adoption)
for exact revisions, source sections, and verification limits.

| Authority | Existing Vora record | Published candidate | Applicability |
| --- | --- | --- | --- |
| AI/ML Engineering Framework | Active engineering baseline v2.1.0 | v3.0.0 | AI/ML capabilities and claims, plus the whole planner workflow, including deterministic decisions. |
| AI Agent Governance Framework | v3.0.1 candidate and current local instructions | v3.2.0 | Development, validation and review assistance on approved paths. Runtime product authority is assessed separately. |
| Centralized Repository Governance | v1.1.0 reference and existing applicable controls | v1.2.0 | Repository review, authority, rights, and activation boundaries. |

Candidate publication leaves the existing local instructions, approval
boundaries, and production CD pause in effect.

### Compatibility and local safeguards

| Comparison | Assessment and remaining decision |
| --- | --- |
| Engineering candidate and v2.1.0 baseline | The migration and evidence guidance support retaining the existing design and evaluation records. Apply the v3 capability overlays when assessing new work. Trace evidence to each intended use, candidate and decision. Protect chronological splits, leakage controls, and confirmatory independence. Keep original findings and restrictions when evidence is reused. |
| Engineering and agent governance | The engineering verification criteria can be planned under current local permissions. Routine safe static checks can be assigned to approved assistants. The Owner runs project-model, real-data and protected evaluation work. Representative validation with restricted inputs and target deployment require their respective authorization. |
| Agent candidate and local instructions | v3.2.0 replaces preset risk profiles with task-specific checks of capability, instructions, permissions and risk. The proposed instruction migration would update the pin and selection language, retain applicable engineering, research, Python and production safeguards, and point to the verification record. Preserve the issue-first workflow, release-only `main`, urgent fixes through `dev`, Owner-only Git and GitHub writes, and protected execution. The Owner must approve the exact instruction revision and verify discovery, precedence, limits and required technical denials on each affected path before relying on it. |
| Central candidate and Vora controls | The written rules support a conditional solo review path while retaining independent review where required. Effective review rules, eligible reviewers, code-owner requirements, bypasses, required checks and protections must be verified before local activation. Track repository-control work through [#151](https://github.com/chathuranga-sudusinghe/vora-agentic-decision-intelligence-platform/issues/151). |

### Engineering evidence crosswalk

The v3.0.0 common core is REQ, ARCH, RISK, EVAL and ADOPT. Apply the
[capability overlays](../references.md#framework-and-governance-adoption)
to each scope according to its actual or proposed behavior.

| Scope | Proposed overlay selection | Evidence and limits |
| --- | --- | --- |
| Implemented Favorita forecasting baseline | DATA and EXP for the governed comparison, INT for the serving boundary, and REL for any promoted artifact. | The [experiment design](../forecasting/favorita/favorita-forecasting-experiment-design.md), [temporal contract](../forecasting/favorita/favorita-temporal-validation-contract.md), [metrics](../forecasting/favorita/favorita-forecasting-evaluation-metrics.md), and [uncertainty record](../forecasting/favorita/FAVORITA_FORECAST_UNCERTAINTY.md) support the claims and limits recorded there. Any change in method, data, model or claim requires reassessing which evidence still applies. |
| Historical AWS backend demonstration | INT, REL and DEP for the recorded backend boundary. OPS and CHANGE apply to any renewed or continued reliance. | The [hosting ADR](../architecture/adr-minimum-aws-hosting.md), [runbook](../deployment/ADIP_BACKEND_FIRST.md), and [HTTPS promotion record](https://github.com/chathuranga-sudusinghe/vora-agentic-decision-intelligence-platform/pull/127) identify the bounded design and historical checks. Current revision, effective permissions, availability, denial behavior, monitoring and recovery need fresh evidence before reliance. |
| Proposed v1.0.0 planner MVP | DATA and INT for scoped stock evidence and the backend/frontend contract. Assess AUTH at the disposition write boundary. REL, DEP, OPS and CHANGE apply as the integrated candidate approaches release, deployment and reliance. | The [planner architecture](../architecture/v1.0.0-planner-mvp-architecture.md) records design criteria. Accept the backend contract first, then verify the frontend and backend together with the authorized planner, representative inputs, failure paths, durable audit, accessibility and recovery. Evaluate SAP or MCP only if selected for the intended use. Reassess GEN, RAG and PROTO if the corresponding capabilities enter scope. |

### Review and activation

Central v1.2.0 allows documented Owner review as the sole human review only
after central and Vora-specific review activation, for an eligible low-risk
solo PR into `dev`, and where stricter policy or native approval requirements
permit it. Record the issue, risk rationale, exact head and target revisions,
applicable checks, findings and decision. Governance, safeguard and review
changes, including this adoption candidate, require qualified independent human
review. Stable releases and new public disclosure also require that review.
AI-assisted review can check sources and evidence. Independent human review and
native GitHub approval each have their own eligibility and evidence requirements.

| Decision or observation | Status and evidence required |
| --- | --- |
| Upstream publication | All three candidate tags were verified as published stable releases. |
| Central policy activation | The pinned central adoption record reports activation pending. Confirm a recorded activation decision for the applicable revision and scope before relying on it. |
| Vora framework adoption | Pending review of the exact candidate and explicit Owner acceptance. Any operational instruction migration remains a separate approval. |
| Vora review-policy activation | Pending central activation, local review and control evidence, and the separate Owner activation decision. Until both activations take effect, follow the [sole-maintainer independent review procedure](https://github.com/chathuranga-sudusinghe/.github/blob/41ac62fe7359991391c0762fc62d3fc160713f85/docs/repository-security.md#independent-review-for-sole-maintainer-repositories) and applicable host safeguards. |
| Observed enforcement | Fresh-session instruction and isolated enforcement checks are pending. Separately verify authorized and denied cases and effective rules against the approved scope before reliance. |

### Recovery

For a rejected candidate, retain the assessment, review findings and negative
evidence. For an integrated documentation candidate that needs correction,
prepare a scoped revert through `dev` using #161's pre-candidate commit
`f594623105a4933b1547c372b5d67f6a52e3f4bb` as the recovery reference.
The recovery references are engineering v2.1.0, the v3.0.1 agent candidate and
current local instructions, and centralized v1.1.0. Before any future activation,
record the exact approved revisions and an Owner-held baseline of effective
settings and protections. On drift or control failure, pause the affected path,
preserve redacted evidence, and restore the verified baseline under Owner
authority. Repeat affected instruction and enforcement checks before resuming.
