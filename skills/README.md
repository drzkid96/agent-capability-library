# Publishing skills

Install the platform-specific publish-capability folder as an Agent Skill.

- [ChatGPT / Codex](chatgpt/publish-capability/)
- [Claude / Claude Code](claude/publish-capability/)

For ChatGPT or Claude's upload interface, ZIP the selected publish-capability folder with the folder itself at the archive root. For coding agents, install or provide the folder according to the platform's supported skills workflow. Both variants share identical core instructions, release schema, and Python packager; their publishing adapters differ. Update both core copies together.

Example: "Package this capability and publish it to my Agent Capability Library."

The skill packages only a curated release; an explicit public-publishing request and authorized GitHub access are required to publish. No skill grants additional repository permissions. Tested locally: reproducible ZIP bytes, archive integrity, per-file checksum verification, rejection of blocked filenames, symlinks and missing required content. Real agent invocation and publication are not covered by these local checks.

## Version 1.1

One capability, one home. The publisher checks exact and overlapping source hashes against the current library, then reviews functional equivalence before publishing. Unchanged releases are skipped; improvements update the canonical entry. See [duplicate policy](chatgpt/publish-capability/references/dedup.md) and [page writing guide](chatgpt/publish-capability/references/editorial.md). Both platform variants include the same duplicate checker and local regression tests.
