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
