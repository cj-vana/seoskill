# Forge Project

## Description
Install the completed `seo-aeo` Claude Code skill on this machine as a user-level skill and prepare this workspace as a public-ready repository. The repo should be as complete as possible for public use: CI, README, contributing guidance, license/security/community docs, issue/PR templates, test commands, and any packaging/install scripts needed to make the skill easy to install and maintain.

The existing skill is already implemented under `.claude/skills/seo-aeo/`. This Forge run should include the current uncommitted CSV-profiler hardening fixes from fictional-project testing, then package and validate the repository for local installation and public sharing.

## Constraints
- Deliverable should be hybrid: code/config/scripts plus public-facing documentation.
- Install target is user-level Claude skills on this machine.
- Go as deep as possible on public repository readiness.
- Confirm before network-visible actions such as creating a GitHub repo, pushing commits, or publishing releases.
- Include the existing uncommitted GA4/GSC CSV profiler fixes in this work.
- Preserve the existing skill behavior: analysis-first, approval-gated external tools and repo edits, evidence-gated content output, and no invented SEO/AEO metrics.

## Context
- Greenfield/Brownfield: Brownfield packaging of an already-built skill repository.
- Platform: macOS local machine, Claude Code user skill installation, public GitHub-style repository readiness.
- Deliverable type: hybrid
- Date: 2026-05-05

## Intake Q&A

### What kind of deliverable should this Forge run produce?
Hybrid: package/install the existing skill plus add public-repo docs, CI, and contributor files.

### How should the skill be installed on this machine?
User skill: install/copy it into the user-level Claude skills location so it is available across local repos.

### How far should public repository work go?
As deep as possible: prepare the repository comprehensively for public use and be ready to create/push a public repo, but still ask before actual network-visible GitHub actions.

### What should happen to the existing uncommitted CSV-profiler fixes?
Include them in this packaging Forge run.

## Deep Questioning Decisions

### License
Use MIT for the public repository.

### Installer overwrite behavior
If `~/.claude/skills/seo-aeo/` already exists, the installer should back it up and replace it by default. Backups must be scoped to the exact `seo-aeo` skill target, not broader Claude configuration.

### Actual local install
This Forge run should perform the actual user-level install on this machine after validation and dry-run checks pass.

### Plugin or marketplace metadata
Defer Claude Code plugin/marketplace metadata. Support direct user-level skill install for this release.

### CI strictness
Use maximum practical CI strictness: tests, validation, installer dry-run, linting, markdown checks, and packaging-boundary checks where feasible.

### CI network policy
CI may install validation tools and use setup actions, but must not run live SEO crawls, external site audits, paid tools, or hidden networked skill behavior.

### Public examples
Ship minimal examples only: invocation snippets and existing synthetic fixtures/examples. Do not add generated run artifacts or real analytics/search exports.

### Issue attachments
Issue templates may allow attachments, but docs should still warn users to avoid posting secrets or sensitive analytics/customer data.

### Release/package artifact
Do not build a release zip/tar artifact in v1. Use direct clone/manual copy and installer scripts.

### Public repo identity
Use `cj-vana/seoskill` as the public-facing repository identity in docs.

### Support and security
Use GitHub-first support: GitHub issues/discussions-style guidance for support and GitHub private vulnerability reporting/security advisory guidance for security reports.

### CSV profiler shareable output
Keep current sample-row behavior and document warnings. Do not change the default to zero sample rows.
