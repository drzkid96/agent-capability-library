---
name: publish-capability
description: Package a reusable code capability, proof of concept, library, algorithm, or reference implementation for the Agent Capability Library. Use when asked to release, open-source, publish, or package a technical breakthrough for other AI agents, rather than build a complete application. Prepare and validate the package and publish to GitHub when explicitly requested.
---

# Publish a capability

Destination: https://github.com/drzkid96/agent-capability-library

Release the capability, not the application. Preserve the useful working mechanism, not every historical experiment or product-specific wrapper. Do not manufacture an app, GUI, installer, customer documentation, or new use case unless requested.

## Workflow

1. Identify the exact source and working behavior from the current task, provided files, or authorized repository. Inspect the current target repository, its `AGENTS.md`, `CONTRIBUTING.md`, `catalog.json`, and release template. Do not guess missing source or use stale copies.
2. Stage only the reusable mechanism and necessary assets in a new directory named for the capability's lowercase kebab-case ID. Remove secrets, private client/employer material, personal data, machine-specific paths, caches, generated clutter, and unrelated code. Check ownership, license compatibility and dependency redistribution rights; do not assume the library's MIT license covers the user's source. Block public publication if rights or sensitive contents are unresolved. Do not silently change source licenses.
3. Produce `README.md` (mechanism, interface, dependencies, runnable example, constraints), `SKILL.md` (valid agent-skill metadata and integration instructions), `VALIDATION.md` (actual environment, commands, results, failures and untested behavior), `LICENSE` (applicable terms), `release.json` (catalog entry), and `src/`, `examples/`, `tests/` with meaningful files. Prefer a small self-contained implementation and reproducible fixtures. Include notices and attribution where required. See `references/release-format.md`.
4. Run appropriate tests and inspect actual outputs in an available environment. Preserve working behavior and record evidence. Mark experimental when required checks are unavailable or incomplete. Never claim success on a test that was not run. For CAD, distinguish file generation from native application/grip/geometry validation.
5. Run `python3 scripts/package_release.py STAGED_DIR OUTPUT_DIR` from the skill folder, with an output directory outside the staged directory. This creates a versioned ZIP, file checksums and a catalog-entry JSON. Inspect the archive and review the actual files for disclosure risks; automated checks are only a narrow screen. If no execution environment is available, do not fabricate a ZIP or test report.
6. Read `references/platform.md` for publication. An explicit request to publish or upload to the library authorizes the intended public write, subject to any platform approval requirements and the rights/security checks above. Packaging alone is not authorization to publish. Add the curated source and checksum manifest under `capabilities/<id>/` and upsert its entry in `catalog.json`, preserving all unrelated entries. Update README only if needed to avoid a stale index. For an update, inspect the current version, increment appropriately, preserve history, and avoid destructive overwrite. Prefer one commit or a PR; do not force-push or change visibility/settings. Never publish an unrelated folder or credentials. A Git tag or GitHub Release is optional and must not be claimed unless verified.
7. Read back the remote files and catalog from the committed revision, verify the version and manifest, and confirm the actual branch or PR status. Report the repository/capability link, version, commit or PR, local package, validation status, and unresolved blockers. If remote write or binary transfer is unsupported, return the prepared package and precise remaining steps instead of claiming publication.

Default output: one compact release report with links and the tested/untested distinction. No filler.
