# Vora ADIP reference register

The sources below support the [governance adoption candidate](governance/AI_AGENT_GOVERNANCE_ADOPTION.md).
Source verification date: 6 December 2026.

| Publisher and source | Version, section, and application | Tool and evidence limit |
| --- | --- | --- |
| Chathuranga Sudusinghe, [AI Agent Governance Framework release](https://github.com/chathuranga-sudusinghe/ai-agent-governance-framework/pull/26) | v3.0.1, 29 November 2026. Release record for Vora ADIP's candidate pin. | GitHub connector and WSL checkout. Release authorization does not establish Vora ADIP adoption. |
| Chathuranga Sudusinghe, [Governance core](https://github.com/chathuranga-sudusinghe/ai-agent-governance-framework/blob/v3.0.1/docs/governance-core.md) and [Project adoption](https://github.com/chathuranga-sudusinghe/ai-agent-governance-framework/blob/v3.0.1/docs/project-adoption.md) | v3.0.1. Core §§5.2–5.6, 6.2, and 13 and adoption §§1–5 support authority, branch roles, restricted runs, verification, and acceptance. | Pinned files inspected from the WSL checkout. Technical enforcement is pending by execution path. |
| Chathuranga Sudusinghe, [AI tool governance](https://github.com/chathuranga-sudusinghe/ai-agent-governance-framework/blob/v3.0.1/docs/ai-tool-governance.md) | v3.0.1. Risk profiles and verification guide fresh-session instruction and enforcement checks. | Desktop coding and independent review surfaces. Effective application versions, instruction budgets, and control coverage are pending. |
| GitHub, [Linking a pull request to an issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue) | Living documentation. Keyword and manually linked PR sections inform the `Refs #N` policy and merge checks. | GitHub repository metadata and documentation lookup. Vora ADIP closure settings and effective behavior are pending. |
| Astral, [Locking and syncing](https://docs.astral.sh/uv/concepts/projects/sync/) | Living documentation. Checking the lockfile, automatic lock and sync, and optional dependency sections inform the Python dependency policy. | WSL `uv 0.13.0` observed. The Owner-generated lock passed the offline freshness check. Locked local, CI, and Docker installations remain unverified. |

## Identity and architecture reconciliation

Sources reviewed on 10 December 2026 for
[Issue #157](https://github.com/chathuranga-sudusinghe/vora-agentic-decision-intelligence-platform/issues/157).

Active documentation uses Vora ADIP as the project name. The former name is
retained in historical records and legacy release references. Exact runtime and
CI identifiers are retained where operators need the configured values. Removal
of the standalone README AI Usage section was approved for this change.

| Source | Scope and evidence limit |
| --- | --- |
| [Vora ADIP repository](https://github.com/chathuranga-sudusinghe/vora-agentic-decision-intelligence-platform) and [architecture plan at the #161 baseline](https://github.com/chathuranga-sudusinghe/vora-agentic-decision-intelligence-platform/blob/67d2f2d12e8a0723e5e74e435987145d7c349baf/docs/architecture/ADIP_V2_FLAGSHIP_ARCHITECTURE_PLAN.md) | The repository is the canonical link for Vora Agentic Decision Intelligence Platform. Implementation and delivery definitions were inspected at `0c2beb00ad39de8c892471b387341a08ecc64374`. The pinned plan preserves the broader design and its evidence links before the release-specific architecture and roadmap consolidation. |
| [Pinned governance core](https://github.com/chathuranga-sudusinghe/ai-agent-governance-framework/blob/ff14ec65e23bdb44577a995c3c21a4aef453d753/docs/governance-core.md) and [centralized governance v1.1.0](https://github.com/chathuranga-sudusinghe/.github/tree/v1.1.0) | The candidate pin governs implementation and evidence boundaries. Centralized governance supplies the shared repository policy. Live enforcement requires separate verification. |
| [Vora OIAP](https://github.com/chathuranga-sudusinghe/vora-office-intelligence-automation) | Editorial and structure reference. Vora ADIP implementation claims rely on this project's own sources and validation records. |
| [HTTPS promotion PR #127](https://github.com/chathuranga-sudusinghe/vora-agentic-decision-intelligence-platform/pull/127) and [deployment runbook](deployment/ADIP_BACKEND_FIRST.md) | The promotion PR records historical apply and endpoint results. Current service revision, deployment controls, and availability require fresh evidence. |

## Vora ADIP v1.0.0 planner MVP

Sources verified on 2026-12-13 for [Issue #161](https://github.com/chathuranga-sudusinghe/vora-agentic-decision-intelligence-platform/issues/161)
and the [planner architecture and transition record](architecture/v1.0.0-planner-mvp-architecture.md).
The date applies to the entries in this section. External publications inform
the proposed decisions. The architecture record identifies the assessed Vora
revision and links directly to the evidence for existing behavior.

### Requirements, architecture, and risk

| Publisher and source | Edition, verified section, and finding | Application and evidence limit |
| --- | --- | --- |
| ISO, IEC, and IEEE, [Requirements engineering](https://www.iso.org/standard/72089.html) and [Architecture description](https://www.iso.org/standard/74393.html) | ISO/IEC/IEEE 29148:2018 and 42010:2022, public catalogue abstracts. The former covers requirements processes and their information items. The latter covers the structure of architecture descriptions and their viewpoints. | Structure the intended use, actor and system boundaries, decision gates, and acceptance criteria. Verification covered public abstracts. Clause-level application and conformance remain unevaluated. |
| NIST, [AI Risk Management Framework](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf) | AI RMF 1.0, 2023, §5.2 and MAP 1.1 and 1.5. Record intended use, users, settings, impacts, and risk tolerances. | Define planner use and failure boundaries before selecting optional AI capabilities. Use the framework as risk guidance. Project thresholds and safeguard effectiveness require local evidence. |
| AI/ML Engineering Framework, [v3.0.0 release](https://github.com/chathuranga-sudusinghe/ai-ml-engineering-framework/releases/tag/v3.0.0) and [Verification and acceptance](https://github.com/chathuranga-sudusinghe/ai-ml-engineering-framework/blob/88e7282fa96a0220a0846884f336ae12cbb0afe8/framework/verification-and-acceptance.md#decision-criteria) | The published release tag resolves to `88e7282fa96a0220a0846884f336ae12cbb0afe8`. Planning and decision criteria distinguish design, input readiness, integrated verification, intended-use validation, release, and deployment. | Inform the proposed evidence structure and freeze criteria before confirmation. v2.1.0 remains the active project baseline until a separate adoption decision. |

### Stock evidence and external sources

| Publisher and source | Edition, verified section, and finding | Application and evidence limit |
| --- | --- | --- |
| SAP, [Stock – Multiple Materials](https://help.sap.com/docs/SAP_S4HANA_CLOUD/aff0b3f5f46c42a2b2c0fabfc233bab2/f27e02758591469fa489705a1d212df4.html) and [Knowledge Base Article 3012623](https://userapps.support.sap.com/sap/support/knowledge/en/3012623) | SAP S/4HANA Cloud Public Edition. The 2608 app page identifies Stock – Multiple Materials as `F1595`. The public article, Cause and Resolution, documents the future reporting date when the filter is unset. | An F1595 candidate export requires explicit date and scope plus independent evidence of effective time. Tenant access, effective-time precision, completeness, and confirmed-zero semantics require source-specific evidence. |
| SAP, [SAP API Policy](https://help.sap.com/doc/sap-api-policy/latest/en-US/API_Policy_latest.pdf) | v.4.2026a, §§1.1 and 2.1–2.2.2. Published API use is bounded by documented use and API controls, with specific restrictions on AI-driven API sequences and systematic extraction. | Keep live SAP reads behind an explicit documented-use and entitlement decision. Export rights and tenant configuration require separate evidence. The [pilot ADR](architecture/adr-sap-read-only-inventory-pilot.md) defines the proposed project contract and reconciliation. |

### API and security

| Publisher and source | Edition, verified section, and finding | Application and evidence limit |
| --- | --- | --- |
| OpenAPI Initiative, [OpenAPI Specification](https://spec.openapis.org/oas/v3.1.2.html) | v3.1.2, §§4.8.10 and 4.8.30. Operation descriptions capture interface details and declared security requirements. | Describe the planner API and check it with a representative consumer. The exact emitted version and consumer compatibility need implementation evidence. Runtime authorization needs its own verification. |
| NIST, [Secure Software Development Framework](https://doi.org/10.6028/NIST.SP.800-218) | SP 800-218 v1.1, 2022, PW.1.1 and PW.1.2. Assess design risks and record security requirements and design responses. | Trace identity, tenant isolation, stale decisions, and safe failure to planned checks and release gates. Successful control behavior and target enforcement require separate evidence. |

### Identity and persistence

| Publisher and source | Edition, verified section, and finding | Application and evidence limit |
| --- | --- | --- |
| OpenID Foundation, [OpenID Connect Core](https://openid.net/specs/openid-connect-core-1_0.html) | 1.0 incorporating errata set 2, 2023, §§3.1.3.7 and 5.7. ID tokens require validation. Issuer and subject together supply a stable user identifier. | Assess an approved identity provider and map verified identity to server-side tenant membership. Provider, session design, authorization, and revocation remain project decisions requiring runtime evidence. |
| PostgreSQL Global Development Group, [Transactions](https://www.postgresql.org/docs/18/tutorial-transactions.html) | PostgreSQL 18 documentation, §3.4. A transaction commits its operations together or leaves them unapplied on failure. | Evaluate atomic decision and audit writes, including partial failure and retry. The reference establishes transaction semantics. Supported database version, idempotency enforcement, migration, and restore remain to be decided and verified. |

### Workflow accessibility

| Publisher and source | Edition, verified section, and finding | Application and evidence limit |
| --- | --- | --- |
| W3C, [Web Content Accessibility Guidelines](https://www.w3.org/TR/2024/REC-WCAG22-20241212/) | WCAG 2.2 Recommendation dated 2024-12-12, §§2.1.1, 2.4.3, 3.3.8, 4.1.3, and 5.2.3. The selected criteria cover keyboard operation, focus order, accessible authentication, and status messages. Complete-process conformance applies across the steps of a workflow. | Select the applicable criteria and verify sign-in through disposition, including fallback. #161 records design criteria. Conformance and the accessibility of the chosen identity flow remain unevaluated. |

### Delivery and recovery

| Publisher and source | Edition, verified section, and finding | Application and evidence limit |
| --- | --- | --- |
| SLSA project, [Build provenance](https://slsa.dev/spec/v1.2/build-provenance) | Approved SLSA v1.2 specification, Purpose, Model, and BuildDefinition. Build provenance identifies the build process and relates its artifacts to inputs. | Identify both release artifacts by digest and trace their build inputs to the assessed source. The reference supports the evidence design. No SLSA level is claimed. |
| AWS, [Plan for disaster recovery](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/plan-for-disaster-recovery-dr.html) | AWS Well-Architected Reliability Pillar, living guidance, REL13-BP01–BP03. Set business-based recovery objectives and test the recovery strategy. | Set restore limits for durable decisions and verify recovery before target authorization. The guidance supplies no Vora recovery result or live AWS evidence. |

### Documentation paths and historical citations

| Publisher and source | Version, verified section, and finding | Application and evidence limit |
| --- | --- | --- |
| GitHub, [About the repository README file](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes#relative-links-and-image-paths-in-markdown-files) | Living documentation, verified 2026-12-13. The relative-link section describes resolution from the current file and branch. | Rebase relative links when moving documentation and verify their destinations and fragments against the candidate tree. Local checking covers the inspected Markdown links. GitHub rendering remains a separate observation. |
| GitHub, [Getting permanent links to files](https://docs.github.com/en/repositories/working-with-files/using-files/getting-permanent-links-to-files) | Living documentation, verified 2026-12-13. The permalink procedure explains linking to a file version through its commit SHA. | Preserve the original architecture and historical sections at the assessed baseline. A permalink identifies the cited revision. The record's original evidence and limits still govern its use. |

## Framework and governance adoption

Publication and tag verification was recorded on 2026-12-13 for
[Issue #161](https://github.com/chathuranga-sudusinghe/vora-agentic-decision-intelligence-platform/issues/161).
Selection used the highest numeric SemVer among published stable GitHub
releases. Drafts, prereleases, and tag-only entries were excluded. Exact tag
refs, annotated tag targets where applicable, and commit identities were
checked. For this change, all candidate and prior pins were also resolved to
commits in the WSL source checkouts. The status and evidence decisions are in
the [Vora adoption record](governance/AI_AGENT_GOVERNANCE_ADOPTION.md#framework-and-governance-adoption-under-161).

| Publisher and authority | Published adoption candidate | Prior Vora pin or reference |
| --- | --- | --- |
| Chathuranga Sudusinghe, AI/ML Engineering Framework | [v3.0.0](https://github.com/chathuranga-sudusinghe/ai-ml-engineering-framework/releases/tag/v3.0.0), published 2026-12-12, commit `88e7282fa96a0220a0846884f336ae12cbb0afe8` | [v2.1.0](https://github.com/chathuranga-sudusinghe/ai-ml-engineering-framework/tree/7c8ea2ec5bb212c9aea15e47cf4212df1efd26a0), active engineering baseline, published as *Enterprise AI/ML Engineering Framework v2.1* |
| Chathuranga Sudusinghe, AI Agent Governance Framework | [v3.2.0](https://github.com/chathuranga-sudusinghe/ai-agent-governance-framework/releases/tag/v3.2.0), published 2026-12-11, commit `409d624d8fefa2fe3a36835530df7f5a558be6d4` | [v3.0.1](https://github.com/chathuranga-sudusinghe/ai-agent-governance-framework/tree/ff14ec65e23bdb44577a995c3c21a4aef453d753), prior candidate named in the current local instructions |
| Chathuranga Sudusinghe, Centralized Repository Governance | [v1.2.0](https://github.com/chathuranga-sudusinghe/.github/releases/tag/v1.2.0), published 2026-12-10, commit `41ac62fe7359991391c0762fc62d3fc160713f85` | [v1.1.0](https://github.com/chathuranga-sudusinghe/.github/tree/a18a513f2bb0890933f2976a0ef900005543a04b), prior centralized reference |

| Commit-pinned primary source | Verified section and application | Evidence limit |
| --- | --- | --- |
| AI/ML Engineering Framework, [Project adoption](https://github.com/chathuranga-sudusinghe/ai-ml-engineering-framework/blob/88e7282fa96a0220a0846884f336ae12cbb0afe8/docs/project-adoption.md#resolve-versions) and [Migration](https://github.com/chathuranga-sudusinghe/ai-ml-engineering-framework/blob/88e7282fa96a0220a0846884f336ae12cbb0afe8/docs/migration.md#what-changes-for-adopters) | Resolve versions, Existing project, Compatibility and updates, and What changes for adopters. Select and assess the three applicable sources together, carry forward scoped evidence and preserve the approved baseline during review. | Supports the transition proposal. Vora-specific acceptance and recovery evidence remain separate. |
| AI/ML Engineering Framework, [Gate crosswalk](https://github.com/chathuranga-sudusinghe/ai-ml-engineering-framework/blob/88e7282fa96a0220a0846884f336ae12cbb0afe8/docs/migration.md#gate-crosswalk) | Gate crosswalk. Maps v2.1.0 gates 1–8 to v3 decision criteria for design, readiness, evaluation, delivery, and operations. | Carry forward evidence within its original scope and assess it against the applicable v3 criterion. |
| AI/ML Engineering Framework, [Profiles and applicability](https://github.com/chathuranga-sudusinghe/ai-ml-engineering-framework/blob/88e7282fa96a0220a0846884f336ae12cbb0afe8/framework/profiles.md#capability-overlays) and [Verification and acceptance](https://github.com/chathuranga-sudusinghe/ai-ml-engineering-framework/blob/88e7282fa96a0220a0846884f336ae12cbb0afe8/framework/verification-and-acceptance.md#decision-criteria) | Common core, Capability overlays, Scale verification by risk, Decision criteria and Protected evaluation. Apply the core to the deterministic planner and add overlays for material inputs, contracts, actions and operating exposure. Separate candidate verification, release, deployment and reliance. | Existing results cover their original scope. Integrated planner evidence and current target readiness remain pending. |
| AI Agent Governance Framework, [v3.2.0 change record](https://github.com/chathuranga-sudusinghe/ai-agent-governance-framework/blob/409d624d8fefa2fe3a36835530df7f5a558be6d4/CHANGELOG.md#v320), [Governance core](https://github.com/chathuranga-sudusinghe/ai-agent-governance-framework/blob/409d624d8fefa2fe3a36835530df7f5a558be6d4/docs/governance-core.md) and [Project adoption](https://github.com/chathuranga-sudusinghe/ai-agent-governance-framework/blob/409d624d8fefa2fe3a36835530df7f5a558be6d4/docs/project-adoption.md) | v3.2.0 changes, core §§4–6, 8.5, 9, 11–13, and adoption §§1–5. Compare instructions against the current baseline, retain stricter limits, and use task-specific risk and technical requirements in place of preset risk labels. | Review of the exact operational candidate and affected tool-path verification remain pending. |
| AI Agent Governance Framework, [AI tool governance](https://github.com/chathuranga-sudusinghe/ai-agent-governance-framework/blob/409d624d8fefa2fe3a36835530df7f5a558be6d4/docs/ai-tool-governance.md#verify-before-use) | Owner instruction checks and Owner enforcement checks. Check fresh-session loading and independent technical enforcement on affected paths, with explicit limits on reused evidence. | Provides a verification procedure. No fresh-session or live-control checks were performed under this documentation scope. |
| AI Agent Governance Framework, [Migrate an existing project](https://github.com/chathuranga-sudusinghe/ai-agent-governance-framework/blob/409d624d8fefa2fe3a36835530df7f5a558be6d4/docs/project-adoption.md#migrate-an-existing-project) and [v3.1.0 change record](https://github.com/chathuranga-sudusinghe/ai-agent-governance-framework/blob/409d624d8fefa2fe3a36835530df7f5a558be6d4/CHANGELOG.md#v310) | Apply the migration principles and adoption §§1–5 to compare Vora's current instructions against v3.2.0. The changelog identifies v3.1.0 as the first Apache License 2.0 release. | The migration section provides version-specific guidance for v3.1.0 and v2.1.0 baselines. The v3.1.0 license grant excludes the v3.0.1 release. |
| Centralized Repository Governance, [Governance](https://github.com/chathuranga-sudusinghe/.github/blob/41ac62fe7359991391c0762fc62d3fc160713f85/GOVERNANCE.md#framework-adoption), [Repository security](https://github.com/chathuranga-sudusinghe/.github/blob/41ac62fe7359991391c0762fc62d3fc160713f85/docs/repository-security.md#risk-based-change-review), [Setup checklist](https://github.com/chathuranga-sudusinghe/.github/blob/41ac62fe7359991391c0762fc62d3fc160713f85/docs/repository-setup-checklist.md#review-policy-verification-and-activation) and [adoption record](https://github.com/chathuranga-sudusinghe/.github/blob/41ac62fe7359991391c0762fc62d3fc160713f85/docs/adoption.md#issue-18-review-policy-and-framework-adoption) | Framework adoption, Risk-based change review, Review policy verification and activation, Owner recovery, and the #18 record. Distinguish publication, central activation, destination review activation, human review, and native approvals. | The pinned record shows pending central activation. Vora's effective controls and review activation require separate evidence and decisions. |

## Python distribution rename

Primary sources verified on 2026-12-13 for
[Issue #161 Increment B](https://github.com/chathuranga-sudusinghe/vora-agentic-decision-intelligence-platform/issues/161)
and the [packaging migration procedure](validation/python-packaging.md#distribution-rename-under-161).

| Publisher and source | Verified section and application | Evidence limit |
| --- | --- | --- |
| PyPA, [Names and normalization](https://packaging.python.org/en/latest/specifications/name-normalization/#name-normalization) and [Distribution package vs. import package](https://packaging.python.org/en/latest/discussions/distribution-package-vs-import-package/#what-are-the-links-between-distribution-packages-and-import-packages) | Name normalization and the relationship between distribution and import packages. The old and new names normalize to distinct distribution identities. Both can supply `app` and `pipelines`. | Establishes the naming distinction. Installed import ownership needs an isolated check. |
| PyPA, [Wheel distribution format](https://packaging.python.org/en/latest/specifications/binary-distribution-format/) | Filename convention and the `.dist-info` directory. Inspect wheel metadata for the new distribution name and confirm the existing package contents. | The specification describes the format. It supplies no Vora ADIP build or install result. |
| pip, [Local project installs](https://pip.pypa.io/en/stable/topics/local-project-installs/) and [pip uninstall](https://pip.pypa.io/en/stable/cli/pip_uninstall/) | Regular and editable installs, build artifacts, and uninstall exceptions. Use a clean environment for each path and account for residual metadata when migrating. | Behavior depends on the build backend and the legacy installation. Migration results require an isolated test. |
| Setuptools, [How editable installations work](https://setuptools.pypa.io/en/latest/userguide/development_mode.html#how-editable-installations-work) | An editable installation can register an import finder. Verify module origins and editable distribution metadata when namespace search entries include an import hook. | The backend selects the editable mechanism. The observed hook and resolved module origins apply to the tested environment. |
| Astral, [Locking and syncing](https://docs.astral.sh/uv/concepts/projects/sync/#checking-the-lockfile) | Checking and creating the lockfile, editable installation, and handling of extraneous packages. Generate the lock with `uv`, compare resolution to the baseline, and verify metadata freshness separately from installation. | The regenerated lock passed the offline freshness check with `uv 0.13.0`. The [packaging validation record](validation/python-packaging.md#validation-status) documents the isolated synchronization and install results. |

## Project licensing

Sources checked on 10 December 2026. Published terms and enacted texts inform
the adoption. Asset-level title, applicable agreements, and disclosure
clearance require separate evidence.

| Source | Version, section, and application | Evidence limit |
| --- | --- | --- |
| [Vora OIAP README](https://github.com/chathuranga-sudusinghe/vora-office-intelligence-automation/blob/dev/README.md) | `dev` snapshot, Git blob `fd71e75c0fb5184a12dcd1b566f50e08ed3978b3`. Contents, architecture and evidence layout, and the About Vora statement inform Issue #155. | Editorial reference. ADIP capability claims use ADIP source and documented evidence. |
| [OIAP license](https://github.com/chathuranga-sudusinghe/vora-office-intelligence-automation/blob/fb6f52645cb69bbcc245aa1e5efd01a8737fc624/LICENSE), [issue #102](https://github.com/chathuranga-sudusinghe/vora-office-intelligence-automation/issues/102), [PR #103](https://github.com/chathuranga-sudusinghe/vora-office-intelligence-automation/pull/103) | Pinned six-section implementation and merged adoption record | ADIP sections 3–6 carry over verbatim. Title and disclosure are assessed for ADIP. |
| [Portfolio Licensing Standard](https://github.com/chathuranga-sudusinghe/.github/blob/v1.1.0/docs/intellectual-property.md#proprietary-portfolio-licensing-standard-v10), [copyright policy](https://github.com/chathuranga-sudusinghe/.github/blob/v1.1.0/COPYRIGHT.md), [contribution procedure](https://github.com/chathuranga-sudusinghe/.github/blob/v1.1.0/docs/contributor-access.md#onboard), [security review](https://github.com/chathuranga-sudusinghe/.github/blob/v1.1.0/docs/repository-security.md#independent-review-for-sole-maintainer-repositories), [publication gate](https://github.com/chathuranga-sudusinghe/.github/blob/v1.1.0/docs/repository-setup-checklist.md#in-place-public-release-readiness) | Central governance v1.1.0 and Portfolio Licensing Standard v1.0. The live [permission route](https://github.com/chathuranga-sudusinghe/.github/blob/dev/COPYRIGHT.md) is used by LICENSE §5. | Review, approval, access and publication are verified separately. |
| [Favorita dataset governance](governance/FAVORITA_DATASET_SOURCE_AND_GOVERNANCE.md) | Source, access, and permitted use of third-party data | Dataset and downstream artifact rights are assessed separately from the software license. |
| [ADIP licensing adoption issue #155](https://github.com/chathuranga-sudusinghe/vora-agentic-decision-intelligence-platform/issues/155) and [legacy licensing exposure issue #156](https://github.com/chathuranga-sudusinghe/vora-agentic-decision-intelligence-platform/issues/156) | Issue #155 establishes the public-release prerequisite. Issue #156 tracks remediation and verification. | Detailed rights and exposure evidence belongs in private governance records. |
| [GitHub Terms of Service](https://docs.github.com/en/site-policy/github-terms/github-terms-of-service) and [repository licensing guidance](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository) | Terms §§D and J, GitHub inspection, forking, contributions, and AI-related permissions | The applicable account agreement governs. |
| [Sri Lanka Intellectual Property Act](https://www.wipo.int/wipolex/en/legislation/details/6705), [Berne Convention](https://www.wipo.int/edocs/pubdocs/en/wipo_pub_287-accessible1.pdf), [EU Directive 2019/790](https://eur-lex.europa.eu/legal-content/EN/TXT/?qid=1625479656382&uri=CELEX%3A32019L0790) | Act §§6–16 and 160, Berne arts. 5, 6bis and 9, Directive arts. 3, 4 and 7 | Copyright, assignment, statutory exceptions, and mining reservations. Applicability depends on jurisdiction and facts. |
| [Sri Lanka Unfair Contract Terms Act](https://www.parliament.lk/uploads/acts/gbills/english/3517.pdf) and [Consumer Affairs Authority Act](https://caa.gov.lk/web/images/Act/CAA_Act_E.pdf#page=18) | §§2–4 and 10 and §32 respectively, for LICENSE §6 | Application depends on the transaction and applicable law. |
