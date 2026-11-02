---
title: "Current connection audit"
date: 2026-10-24
tags: [tools, integrations, research, production]
---

# Current connection audit

Related: [Research index](INDEX.md) · [Current audit](Current%20connection%20audit.md) · [Adoption plan](Priority%20and%20adoption%20plan.md)

This audit separates what is installed, what is configured, what the agent can see, what answered a read-only probe, and what has passed a production exercise. These are different states. The inventory was taken on2026-10-24 Pacific /2026-10-25 UTC. It is a snapshot, not a background monitor.

## Observed inventory

| Area | Direct evidence | What remains unverified |
| --- | --- | --- |
| Roblox Studio | Existing proxy listed SMASH Universe, place123183928199368, in Edit mode | Runtime captures, native QA sessions, uploads and publishing were not exercised |
| LibMP | Builtin module loaded; backend ready; raw library/data-format IDs65537 | No capture, timing analysis or profiler-state change |
| Scene Analysis | Six documented members readable as functions | Invocation permission, runtime results and performance interpretation |
| Script Profiler | Seven inspected members readable as functions | Actual capture, returned data and client/server comparison |
| Studio testing | Three launch members readable as functions | Multi-client launch, cleanup and virtual input behavior |
| Blender | Blender4.4 executable exists; MCP tool definitions exposed | Status probe failed to connect; no scene read or authoring test |
| Figma | Codex tools exposed; Claude installation record also present | Account file access, writes and current document targeting |
| GitHub | Public repository reads succeeded through existing connector | Private repository scope, workflow execution and write access |
| Rojo | Stored executable reports7.7.1 | Source ownership and live sync agreement for any particular place |
| StyLua | Stored executable reports2.5.2 | Project formatting policy and any proposed formatting diff |
| Selene | Stored executable reports0.32.0 | Current project definitions/config and result interpretation |
| Rokit | Manifest and stored tool binaries present | No tool install or upgrade was attempted |
| Claude Code | Executable reports2.1.283 | Current session plugin loading and connection health |
| Node | Executable reports24.19.0 | Compatibility of individual future packages |
| Obsidian | Executable metadata1.13.7 | Native CLI registration; existing MCP still excluded by project rule |
| FFmpeg | Known bundled executable path exists | No conversion or capture test in this pass; ffprobe sibling not inferred |
| Local knowledge search | Existing project script and README inspected | Index refreshed at final integration; search is not correctness proof |
| Context7 | Directory candidate; two public HTTP requests succeeded | Authenticated connector/MCP use and strict source/version quality |
| Firecrawl | Directory candidate and primary setup docs reviewed | Account, quota, extraction fidelity and crawl behavior |

Evidence: [LibMP receipt](Records/libmp-readiness.json), [sanitized local inventory](Records/local-inventory.json), [read-only probes](Records/read-only-probes.json), [Studio member probe](Records/studio-member-probe.json), [documentation probe](Records/context7-public-endpoint-probe.json).

## Connections that deserve attention

Blender's status response had a top-level non-error flag but contained an explicit connection error. The result is classified as unreachable. A future repair should confirm the open application, matching addon, listener and correct bridge identity before reinstalling anything. No live Blender scene was inspected, so no claim about enabled addons or scene state follows from this failure.

Two differently capitalized Roblox entries appear in local Codex configuration. Their names alone do not establish a conflict. Preserve both until their commands, packages and actual exposed tools can be compared against the known working connection. Do not remove configuration merely to make the inventory look simpler.

Claude's installation record already lists Superpowers7.0.0, Figma2.2.157, ponytail4.10.3 and Roblox-related packages. A plugin can be uninstalled in the Codex directory but installed in Claude. Client-by-client evidence prevents duplicate setup and confusing handoffs.

The local Obsidian connector points at an older vault according to the project instructions. Continue direct filesystem work against SmashBrain. A new Obsidian CLI or remote memory service is optional; neither is required to retrieve the knowledge already written.

## What this pass deliberately does not claim

Member discovery is not a successful profiler run. A service with readable methods may still require a different execution mode or permission when invoked. No play session was started, no camera was moved, no live scripts were edited and no profile capture was initiated.

Installed software is not a verified content pipeline. Eclipse transfer, material export, native animation playback, audio synchronization and device performance all need their own small witnessed exercises. The adoption plan names those exercises rather than treating the presence of another plugin as a quality improvement.
