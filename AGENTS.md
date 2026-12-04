# Instructions for coding agents

This is a catalog of independent technical capabilities, not a monolithic application.

1. Select a capability from catalog.json.
2. Read its README, SKILL.md, license, source, examples and validation record.
3. Inspect dependencies and code before execution. Obtain any required permission before installing or executing untrusted code.
4. Reproduce the example and run the tests. Distinguish automated checks from manual or unverified behavior.
5. Integrate the mechanism into the recipient's project. Preserve verified behavior; choose your own interface and architecture.
6. Report limitations, failed checks, licensing obligations and changes.

For new releases, use templates/capability/ and update the catalog. Do not publish employer-owned code, credentials, private data or proprietary third-party assets without authorization.

For release packaging and publishing, use the platform-specific [publish-capability skill](skills/README.md). The packager requires a release.json catalog entry and generates a SHA-256 manifest. Packaging does not authorize public publication.

Before publication, check the current catalog and implementation for duplicates. Skip unchanged releases, reuse canonical IDs and merge substantive improvements in place. See the [duplicate policy](skills/chatgpt/publish-capability/references/dedup.md) and [editorial guide](skills/chatgpt/publish-capability/references/editorial.md) for clear, engaging capability pages.

---

## Portfolio-wide agent delivery contract (2026-12-04)

Canonical policy: https://github.com/StreetDesignStudio/streetdesignstudio.github.io/blob/main/docs/quality/agent-orchestration.md . Preserve prior AGENTS.md requirements.

1. Before acting read actual default branch HEAD, relevant source and generators, current PRs/issues, tests, last CI; determine canonical ownership and check other agent activity. One writer per file; independent tasks use separate branches.
2. Convert large ambitions to bounded complete user tasks with explicit acceptance. Maintain the rest as a backlog, prioritize repairing existing PRs, and never relaunch another competing rewrite without evidence.
3. Orchestrator owns outcome; delegate only independent tasks with exact paths, input SHA, tests, stop condition and real available tools. Use simpler execution for mechanical tasks and independent critical review for high-risk deliverables; never invent delegation.
4. Truthfully distinguish `implemented`, `checked`, `committed`, `pr`, `merged`, `deployed`, `verified`, `blocked`; name each PASS/FAIL/BLOCKED/NOT RUN test and environment. Never equate code checks with live website, generated DWG with native grip behavior, or plausible art with official engineering guidance.
5. After two identical failed attempts with no changed evidence, stop that approach, record exact blocker and next action. No silent omissions, proprietary disclosure, tokens/secrets, forced pushes, destructive changes, fabricated geometry or bypassed source-integrity gates.
6. Multi-step work leaves a durable issue/PR receipt: user job, acceptance, base SHA, owned files, commit, checks and links, release state, risks and next exact step. Read it on resumption. Written instructions are not actual branch protections.

## Repository-specific controls

Public portable capabilities, not a monolith: preserve all pre-existing AGENTS.md publishing/duplicate/licensing/manifest rules. Each release needs runnable input/output, dependencies, reproducible test, accuracy of limits, meaningful explanation and dedup against catalog.json.
