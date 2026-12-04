# Claude / Claude Code publishing adapter

Use an authorized GitHub connector if it can write the target repository. In Claude Code or another authenticated coding environment, use normal Git or gh with existing credentials to inspect the current branch, stage only intended capability files and catalog changes, commit and push, or open a PR if required. Do not use force-push. If the available sandbox is offline, network-restricted, or cannot write GitHub, return the prepared ZIP and checksum with the exact remaining actions. Do not claim that creating an artifact constitutes publication. Never request credentials in the chat or expose tokens. This skill grants no additional permissions.

Install via Claude Customize > Skills > + > Create skill > Upload a skill; enable code execution where required. For Claude Code use its supported skills directory. Invoke by saying: "Package this capability and publish it to my Agent Capability Library."

Before publishing, obtain a complete current library snapshot and use the duplicate-check workflow. Reuse existing paths, verify unchanged head, and report SKIP without a write when appropriate.
