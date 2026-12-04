# Release format

A capability is independently reusable source, not a finished application. Use the existing library structure and review its latest guidance before publishing.

```
capabilities/<id>/
  README.md
  SKILL.md
  VALIDATION.md
  LICENSE
  release.json
  src/
  examples/
  tests/
  MANIFEST.sha256
```

`release.json` is the exact catalog entry. Example (replace all values):

```json
{
  "id": "example-capability",
  "title": "Example capability",
  "description": "What this implementation actually enables.",
  "version": "0.1.0",
  "path": "capabilities/example-capability",
  "status": "experimental",
  "license": "MIT",
  "tags": ["example"]
}
```

Use an accurate SPDX identifier or license expression where possible; include the actual license terms. A release may be `experimental`, `validated` or `deprecated`. Validated means its documented acceptance checks passed in the specified environment, not that every integration is guaranteed. Document required dependencies and versions, minimal input/output examples, deterministic or tolerance-based checks, edge cases, and validation gaps. For an update, use a new semantic version, retain the repository's prior history, and remove obsolete files only within the intended capability after reviewing the diff.

`MANIFEST.sha256` records SHA-256 hashes of staged files (excluding itself); the packager generates it inside the ZIP, plus a separate ZIP checksum and catalog entry. Publish the staged files and the same manifest to GitHub, not merely an opaque ZIP. Do not include the ZIP inside its own source directory. Prefer an atomic commit with the catalog update. No release may be advertised as published until the remote revision is verified.

Before assigning a new version or publishing, follow [One capability, one home](dedup.md). For the public README, catalog description, and any existing catalog-driven page, follow [Public-facing pages and descriptions](editorial.md).
