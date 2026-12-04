# Publishing a capability

A release should explain what the code does, how to reproduce it, and what has been verified.

Copy templates/capability/ to capabilities/<short-kebab-case-name>/. Replace placeholders, add working code in src/, reproducible examples in examples/, and tests in tests/. Include an applicable license and document third-party dependencies and provenance.

Add an entry to catalog.json with id, title, description, version, path, status, license and tags. Suggested statuses: experimental, validated, deprecated. Validated means documented acceptance checks have passed in the stated environment.

Use semantic versions and Git tags such as <id>-v1.0.0. Record failures and limitations. A GUI, installer, hosted service or extensive end-user tutorial is not required.

Only publish code and assets you have rights to distribute.

Use the [Capability Publisher skills](skills/README.md) for a repeatable release workflow. Include release.json and MANIFEST.sha256 in published source; the packaged release generates both the manifest and catalog entry. Keep public writes scoped to the intended release and preserve unrelated catalog entries.

Before publication, check the current catalog and implementation for duplicates. Skip unchanged releases, reuse canonical IDs and merge substantive improvements in place. See the [duplicate policy](skills/chatgpt/publish-capability/references/dedup.md) and [editorial guide](skills/chatgpt/publish-capability/references/editorial.md) for clear, engaging capability pages.
