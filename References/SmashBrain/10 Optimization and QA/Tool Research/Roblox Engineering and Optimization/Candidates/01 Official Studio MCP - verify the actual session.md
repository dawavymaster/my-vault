---
title: "Official Studio MCP - verify the actual session"
tags: [research, roblox, engineering, tools, integration, candidate]
date: 2026-10-24
evidence_status: primary-source-reviewed-proposed-pilot
implementation_tested: false
---

# Official Studio MCP - verify the actual session

**Type:** Built-in MCP server. **Disposition:** Use existing connection after identity and capability verification.

## Source-backed capability
Roblox documents a built-in MCP server that exposes script access, execution, playtesting, inspection and other tools. The current documentation describes explicit Studio instance identifiers and distinguishes Edit, Client and Server data models. This is a connection surface, not an animation-quality model or a replacement for project rules.

## Original SMASH fit assessment
The practical gain is a shorter evidence loop: identify the actual place, read the relevant current scripts, inspect a symptom and retrieve the resulting logs without copying whole projects into prompts. Existing access should be used before adding another community bridge. A second server with overlapping write tools introduces ambiguity about which process changed the place and which unsaved buffer is authoritative.

Begin a session with an identity receipt: tool namespace, exposed schema/version when available, Studio identifier, place identifier, current play state and task scope. Treat online documentation as expected capability. The installed schema is the callable contract. If a documented tool is absent, report the gap rather than invent its name or switch silently to a different Studio window.

## Exact proposed pilot
In a separately authorized test session, list instances and select the intended disposable place. Read one known script and compare its returned text with the editor. Query one known object's class and attribute. Capture the viewport and console, then deliberately request a nonexistent path to verify that failure is explicit. This first pilot needs no mutation. A subsequent tiny edit/undo trial should target only a disposable script and record the before/after contents.

## Failure and acceptance
Wrong-window reads, stale play-state assumptions and treating a successful tool response as visual approval are stop conditions. Pass the read-only pilot only when identity, text and viewport agree. This does not establish that every tool works or that Claude has learned animation. For SMASH, preserve BZ1 locomotion and unchanged fliers, current scoped combat exceptions, and Theme089/Inked Steel. Never turn a research connection check into automatic save or publication.

## Claude task prompt
“Identify the selected Studio session and inspect only the named subsystem. Return exact evidence and the unavailable checks. Do not infer a write permission or runtime result from connectivity alone.”

## Current local inventory handoff
The coordinator reports a reachable SMASH Studio session in Edit mode on 2026-10-24. This establishes a selected connection, not a successful edit, playtest or visual acceptance. Preserve that session identity when beginning any separately authorized implementation.

## Source, maintenance and cost receipt

- [Roblox primary documentation](https://create.roblox.com/docs/studio/mcp); checked 2026-10-24. Creator-docs path history aa6c8e1829792bd78b94a961d7f70fcfd4519b8a, 2026-08-21; live page checked 2026-10-24, not asserted byte-identical.

Built into Studio/client, not a separate plugin purchase. Studio/account eligibility and installed-version availability still apply.

Apart from explicitly labeled coordinator inventory, evidence is document/repository review, not installed-version verification, package execution, live-game testing or proof that a running Claude session loaded these notes. Source metadata is dated; verify it again before adoption.

Related: [MicroProfiler - frame spikes before optimization](02%20MicroProfiler%20-%20frame%20spikes%20before%20optimization.md) · [Scene Analysis - resource ownership and repeated-use growth](03%20Scene%20Analysis%20-%20resource%20ownership%20and%20repeated-use%20growth.md) · [Luau Language Server - editor intelligence tied to the real tree](18%20Luau%20Language%20Server%20-%20editor%20intelligence%20tied%20to%20the%20real%20tree.md) · [Read-only to reviewed change - a small engineering evidence loop](../Workflows/W01%20Read-only%20to%20reviewed%20change%20-%20a%20small%20engineering%20evidence%20loop.md) · [Research index](../INDEX.md)
