---
title: "Obsidian CLI and correct vault targeting"
date: 2026-10-24
tags: [research, tools, integrations, studio-training]
evidence: primary-docs-and-local-audit
---

# Obsidian CLI and correct vault targeting

Related: [Connection studies](INDEX.md) · [Integration plan](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md) · [Current connection audit](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/Current%20connection%20audit.md)

**Type:** Native desktop CLI. **Readiness:** Executable1.13.7 detected; CLI enablement and command reachability untested. **Cost basis:** Existing desktop application; no extra connector required for filesystem reads. Observed 2026-10-24 Pacific / 2026-10-25 UTC; recheck changing vendor terms before adoption.

## Verified requirement

The current Obsidian CLI documentation requires an appropriate 1.12 installer and CLI registration, and says commands use a running desktop application or launch it. It supports explicit vault targeting. The local executable metadata reports1.13.7, but registration was not tested. [Obsidian CLI](https://obsidian.md/help/cli)

## Project-specific decision

Direct filesystem access remains the approved way to maintain SmashBrain. It is already reliable and avoids the known older-vault MCP connection. A native CLI may add value for opening a specific note, inspecting rendered app behavior or diagnosing a graph issue; it is unnecessary for simply adding a research Markdown file.

Any future CLI call must target SmashBrain explicitly or use its confirmed working directory. Never rely on the currently active vault when several vaults exist. Prefer exact relative note paths over a short filename that could match more than one note. A successful read of a familiar title is not enough: compare the full vault location and a current marker from this research expansion.

## Proposed pilot

Check registration without changing the user's open workspace. Once available, read one uniquely named note and compare its content hash with the filesystem copy. Open that same note only when showing the result helps. If testing a write, use a clearly labeled temporary note within an agreed scratch folder and verify the change through both surfaces. Do not use application-level evaluation or plugin reload merely to make a graph look larger.

## Failure checks

Wrong-vault writes are the primary project hazard. Other checks include an app that launches into a previous workspace, a stale index, duplicate filenames and a tool that reports success while the file was written somewhere else. The existing local search utility already handles the bulk of retrieval without requiring the app to stay open.

Keep this as an optional app-navigation and inspection improvement. No Obsidian settings, community plugins, graph parameters or active workspace were changed. More graph nodes should reflect useful knowledge and real links, independent of the connection technology used to display them.

Related tools: [Existing SQLite vault retrieval](C11%20-%20Existing%20SQLite%20vault%20retrieval.md)
