# ChatGPT / Codex publishing adapter

Use the connected GitHub tools for repository reads and writes when available. Resolve the actual default branch and current revision. Prefer a single Git tree/commit with an expected branch head, or a normal authenticated Git commit and push if an authorized environment supports it. Use a PR if branch policy requires it; do not bypass protection. If only per-file writes are available, verify all files and update the catalog last, reporting any partial publication. For binary files use a supported binary-safe blob upload, or stop rather than corrupt them. Never request credentials in the chat or expose tokens. The skill does not grant GitHub permissions by itself. If the repository cannot be written, attach the prepared ZIP and checksum and report exactly what remains.

Install the skill via ChatGPT Plugins > Skills > Add > Upload from your computer (where available). For Codex, place the skill folder in an appropriate skills directory using its supported installation workflow. Invoke by saying: "Package this capability and publish it to my Agent Capability Library."

Before publishing, obtain a complete current library snapshot and use the duplicate-check workflow. Reuse existing paths, verify unchanged head, and report SKIP without a write when appropriate.
