# Contributing to Vora ADIP

Vora Agentic Decision Intelligence Platform (Vora ADIP) accepts contributions from authorized collaborators. Contributions that improve the project's quality, clarity, reliability, and usability are welcome.

## Contribution Scope

Good contributions include:

- Documentation improvements
- Tests and test coverage improvements
- Small, focused bug fixes
- Examples that clarify supported workflows
- Setup and troubleshooting improvements
- Feature improvements with an approved scope

## License and contribution rights

Technical feedback and bug reports are welcome. Before accepting a new
external original contribution, Vora ADIP requires a written assignment of
the applicable copyright economic rights in that contribution to Chathuranga
Sudusinghe. Both parties must sign the assignment before acceptance. The
assignment preserves contributor attribution and applicable moral rights and
excludes third-party and pre-existing material. Contributors must have
authority to submit their work and comply with applicable licenses and notice
obligations for any third-party material they submit.

See [LICENSE](LICENSE) for the terms governing eligible original Vora ADIP
material. Separately licensed material remains subject to its own terms and
notices. See the
[contributor access and agreements policy](https://github.com/chathuranga-sudusinghe/.github/blob/v1.1.0/docs/contributor-access.md#onboard)
for the assignment procedure.

## Issue-First Workflow

The roadmap is governed through approved GitHub Issues. Before material implementation,
identify an applicable issue or prepare a proposed issue with the problem, evidence,
scope, exclusions, acceptance criteria, and validation. Proposed issue content must
be reviewed and explicitly approved before creation. Implementation requires separate
approval; issue creation alone is insufficient.

Read-only inspection, discussion, and drafts do not require an issue. Contributions
outside approved scope may be declined even when technically sound.

[AGENTS.md](AGENTS.md) defines coding-agent permissions, AI-assistance standards,
protected evidence, and independent-review requirements. Suggested workflow steps
are not permission for automated Git or GitHub operations.

## Contribution Guidelines

- Identify an applicable approved issue before material implementation.
- Keep pull requests small, focused, and easy to review.
- Do not add large or new runtime dependencies without prior approval.
- Do not commit datasets, secrets, credentials, model artifacts, or large generated files.
- Follow the existing project structure and established implementation patterns.
- Run relevant tests and checks before opening a pull request where applicable.
- Avoid unrelated refactoring or formatting changes in the same pull request.

For a fresh locked local environment, install Python 3.12, create `.venv` with
`uv --no-python-downloads venv --python 3.12 --prompt vora-adip .venv`, and run
`uv --no-python-downloads sync --locked --python 3.12 --extra dev` from the
repository root as the Owner or under separately approved install scope.
Activate it with `source .venv/bin/activate` to display `(vora-adip)`. For an
existing environment, follow the [prompt and reinstall instructions](docs/validation/python-packaging.md#source-layout-migration-under-165).
Use `uv --offline --no-cache --no-python-downloads lock --check` to verify the
lock against `pyproject.toml` without network access or Python downloads.
Keep dependency declarations in `pyproject.toml` and generate lockfile updates
with `uv` under approved dependency scope.

## Fork, Branch, and Pull Request Workflow

1. Use an authorized checkout of the repository or an approved fork.
2. After scope approval, create a focused branch from `dev`, such as `docs/issue-157-adip-identity-architecture`. Reuse an appropriate existing branch.
3. Make the smallest change needed to address the issue.
4. Run the relevant tests, checks, or documentation validation.
5. Commit with a clear, concise message.
6. Push the issue branch to the repository or approved fork and open a pull request targeting `dev`. AI coding agents prepare commands and drafts for the Owner, who performs Git state changes and GitHub writes.
7. In the pull request description, explain the purpose and scope, reference the related issue, and record checks run, their outcomes, and any material limitations or pending checks. Use `Refs #N` for intermediate work and follow [the closure rules](AGENTS.md#git-github-and-release-boundaries).

## Good First Contributions

Examples of suitable first contributions include:

- Correcting unclear or outdated documentation
- Adding a focused test for existing behavior
- Improving an error message or troubleshooting note
- Adding a small usage example for an existing feature
- Fixing a reproducible, well-scoped bug
- Clarifying local setup steps without changing runtime behavior

Look for issues labeled `good first issue` for tasks with a defined scope.

## Pull Request Review

Contributions are reviewed for correctness, scope, clarity, tests, security, maintainability, and alignment with the project roadmap. Review may include requests for changes, a narrower scope, or additional validation.

Approval is not guaranteed. Pull requests may be closed when scope is exceeded, planned work is duplicated, unnecessary complexity is introduced, or these guidelines are not followed. Professional discussion and reasonable review time are expected.
