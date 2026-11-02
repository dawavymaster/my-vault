---
title: "Claude MCP scope and version compatibility"
date: 2026-10-24
tags: [research, tools, integrations, studio-training]
evidence: primary-docs-and-local-audit
---

# Claude MCP scope and version compatibility

Related: [Connection studies](INDEX.md) · [Integration plan](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md) · [Current connection audit](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/Current%20connection%20audit.md)

**Type:** Client configuration capability. **Readiness:** Claude2.1.283 verified; existing Roblox and Blender server entries detected. **Cost basis:** Existing subscription and any connected service charges. Observed 2026-10-24 Pacific / 2026-10-25 UTC; recheck changing vendor terms before adoption.

## Version evidence

The local executable reports Claude Code 2.1.283. Current MCP documentation describes some features introduced after that version, including later per-server tool-loading controls. Copying the newest example without checking its version requirement would be unreliable. The docs also distinguish local stdio and remote transports and describe deferred tool discovery. [Claude MCP documentation](https://code.claude.com/docs/en/mcp)

## Proposed connection discipline

Treat Claude's configuration as separate from Codex's. A working Studio call in this chat proves the Codex-side route only. A Claude setup should verify the same target place, then use a read-only status operation before any edit. Likewise, a Blender server entry does not establish that Blender's listener is running or that the addon version matches the bridge.

Prefer project-scoped integration choices for project-specific tooling. Shared provider documentation may justify a wider scope, but do not copy a whole project configuration globally. Avoid duplicate routes that both claim ownership of the same live application. Keep a record of which one performed the successful probe so a later repair does not remove the working path by mistake.

## Usage efficiency

Before adding servers, establish a short baseline task set and record relevant tool calls, failure recovery and useful output. Keep instructions concise and retrieve detailed references only when needed. Do not assume that a newly documented default exists in the installed build, and do not alter settings merely to match an internet tutorial.

The first verification should be read-only and produce a compact result: client version, server identity, expected application, operation, status and timestamp. The second should use a disposable artifact only when an authoring test is actually requested. Failed connection setup must remain visible; a server returning an error inside ordinary text is still a failed operation.

## Decision

Audit existing routes before adding more. An update may be useful when a selected integration requires a newer client, but no update or configuration change was performed here. Current project skills, vault retrieval and direct evidence checks remain the practical bridge from research to better work.

Related tools: [MCP Inspector connection diagnostics](C04%20-%20MCP%20Inspector%20connection%20diagnostics.md) · [Agent Skills packaging and existing Claude plugins](C06%20-%20Agent%20Skills%20packaging%20and%20existing%20Claude%20plugins.md)
