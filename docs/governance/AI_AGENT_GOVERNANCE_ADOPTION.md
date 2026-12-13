# Vora ADIP AI Agent Governance Framework adoption

Status: candidate for independent review and Owner acceptance. This records the
first restructuring work item under [issue #147](https://github.com/chathuranga-sudusinghe/vora-agentic-decision-intelligence-platform/issues/147).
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

The pre-adoption documentation baseline is
`c02c9be4e6282c1ab6ab21fb98087cd999f55cde`. For a rejected candidate, retain the
review and negative evidence. If the candidate has been integrated, prepare a
scoped documentation revert through `dev` for Owner review. Use the separately
approved release path if a release correction is needed. Confirm that restored
instructions and effective controls still enforce the required safeguards before
re-enabling any affected path. Reassess adoption when the pin, tool, discovery
path, permissions, data exposure, or release controls change materially.
