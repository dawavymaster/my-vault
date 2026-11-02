---
title: "MCP Inspector connection diagnostics"
date: 2026-10-24
tags: [research, tools, integrations, studio-training]
evidence: primary-docs-and-local-audit
---

# MCP Inspector connection diagnostics

Related: [Connection studies](INDEX.md) · [Integration plan](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md) · [Current connection audit](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/Current%20connection%20audit.md)

**Type:** Developer diagnostic application and CLI. **Readiness:** Primary docs reviewed; not installed or run. **Cost basis:** Package execution and local resources; verify release license before redistribution. Observed 2026-10-24 Pacific / 2026-10-25 UTC; recheck changing vendor terms before adoption.

## Verified scope

The reference Inspector offers graphical, command-line and terminal clients for MCP diagnostics. Current documentation requires Node 22.19 or newer. The local Node executable reported 24.19.0, satisfying that stated minimum, but no Inspector package was downloaded or executed. [Inspector documentation](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector)

## Why this matters here

A tool can appear in the agent's inventory while its application-side listener is unavailable. That happened with Blender during this audit. An Inspector can help separate server startup, transport negotiation, tool enumeration and individual tool-call failures. It cannot fix a closed application, a disabled addon or a broken exporter by itself.

Use it only after the simpler status check fails. Start with one target server and a tool-list request. Capture a sanitized error category and the tested version. Do not dump environment values, authorization headers or callback URLs into the vault. If a graphical launch prints a token-bearing URL, keep that token out of screenshots and shared reports.

## Proposed acceptance exercise

Create a disposable diagnostic session against a known read-only server. Verify one successful list, one valid read call and one intentionally invalid argument. The report should distinguish transport success from application-level failure. Next repeat the normal client call to prove the diagnostic setup did not accidentally become the only working path.

For local executable servers, check the package release and pin a reviewed version before use. A command beginning with npx can fetch and execute a package; the phrase 'no installation required' does not mean no code runs. Avoid bundling Inspector into every production session merely because it is useful for troubleshooting.

## Decision and boundaries

Keep as a diagnostic option. Do not add it to Roblox itself, ship it with the game or use it as a replacement for Studio's profiler. A passed protocol test says nothing about R6 foot contact, nonmesh effect readability or playable frame time. Those remain artifact and runtime tests. The ideal output is a short reproducible connection diagnosis with a clear next repair, not another permanent background process.

Related tools: [Claude MCP scope and version compatibility](C07%20-%20Claude%20MCP%20scope%20and%20version%20compatibility.md) · [Codex MCP transport and plugin scope](C08%20-%20Codex%20MCP%20transport%20and%20plugin%20scope.md)
