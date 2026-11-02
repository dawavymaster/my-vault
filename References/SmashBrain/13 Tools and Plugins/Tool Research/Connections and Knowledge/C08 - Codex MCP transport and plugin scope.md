---
title: "Codex MCP transport and plugin scope"
date: 2026-10-24
tags: [research, tools, integrations, studio-training]
evidence: primary-docs-and-local-audit
---

# Codex MCP transport and plugin scope

Related: [Connection studies](INDEX.md) · [Integration plan](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md) · [Current connection audit](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/Current%20connection%20audit.md)

**Type:** Client configuration capability. **Readiness:** Local server metadata inspected; Studio route reachable. **Cost basis:** Existing app plus service-specific costs. Observed 2026-10-24 Pacific / 2026-10-25 UTC; recheck changing vendor terms before adoption.

## Verified configuration model

Current official documentation supports local process servers and Streamable HTTP, with local and project configuration options. Hosted web use and local execution do not automatically share all installed tools or account connections. [Official MCP documentation](https://learn.chatgpt.com/docs/extend/mcp?surface=cli)

## Local findings

The inspected config contains node_repl, Blender, Obsidian and two differently capitalized Roblox entries. This is a duplication candidate, not proof both are active or equivalent. The exposed Roblox proxy successfully listed SMASH Universe and reported Edit mode. The Blender status call returned a connection error. The Obsidian route remains excluded by project instructions because it points at an older vault.

Do not delete a duplicate-looking entry merely from its name. First record the actual command identity, provider package, supported tool surface and successful target. A migration should preserve the working connection until the replacement passes the same read-only operation and the user has a reviewable configuration diff. This research deliberately exported only sanitized server names, transport hints and executable basenames.

## Proposed adoption workflow

For a new connection, specify the missing operation and its expected result. Choose an existing connector first. If a direct remote server is justified, use its official endpoint and the client's supported authentication flow. If a local process is needed, verify the application dependency and package release. Keep credentials in the client's intended secret mechanism rather than vault notes or copied command history.

After connecting, test discovery and a read operation separately. A visible plugin tile establishes neither account access nor correct scope. A successful read establishes only that operation at that time. Authoring, upload, publishing and paid generation require their own relevant checks.

## Decision

The current tool surface is already broad enough for research, code, images, files and Studio inspection. Highest value comes from repairing incomplete application paths and improving evidence transfer. Add new servers when they remove a demonstrated workflow limitation, and keep a concise connection register so future sessions can distinguish available tools from tested capabilities.

Related tools: [MCP Inspector connection diagnostics](C04%20-%20MCP%20Inspector%20connection%20diagnostics.md) · [Obsidian CLI and correct vault targeting](C09%20-%20Obsidian%20CLI%20and%20correct%20vault%20targeting.md)
