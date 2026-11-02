---
title: "Non-mesh VFX engine and lifecycle index"
date: 2026-10-16
tags: [vfx, non-mesh, engine, lifecycle, index]
status: researched-production-guidance
implementation: false
---

# Non-mesh VFX engine and lifecycle index

Seven production contracts deepen the earlier broad non-mesh research. They translate an effect's artistic responsibilities into engine questions, transfer checks and failure tests. The examples are proposed designs, not newly rendered or tested Roblox effects.

- [Particle birth and carrier motion](01%20Specify%20particle%20birth%20and%20carrier%20motion%20separately.md) — emission frames, source movement and released residue.
- [Beam paths and texture units](02%20Beam%20paths%20need%20attachment%20axes%20and%20texture%20units.md) — attachment axes, curve sampling, texture flow and changing length.
- [Trail history and lifecycle](03%20Trails%20preserve%20history%20until%20the%20lifecycle%20clears%20it.md) — attachment width, path history, teleports, clearing and pool reuse.
- [Flipbook performance and sampling](04%20Flipbook%20lifetime%20and%20texture%20sampling%20change%20the%20performance.md) — internal shape timing, lifetime, filtering, alpha edges and fallback.
- [Birth, cancellation and replay authority](05%20Separate%20effect%20birth%20cancellation%20and%20replay%20authority.md) — duplicate events, stale callbacks, retirement and precise replay guarantees.
- [Cost measurement and quality tiers](06%20Measure%20non-mesh%20cost%20without%20erasing%20the%20attack.md) — actual device evidence, first-use behavior, overlap and semantic quality reduction.
- [Forge editor/runtime/export contracts](07%20Verify%20Forge%20editor%20runtime%20and%20export%20as%20separate%20contracts.md) — documented ambiguities, version evidence and minimal transfer witnesses.

Primary Roblox and creator documentation was read during this pass. No asset pack, texture, plugin or runtime was downloaded or installed. No live game was changed. No source video, audio, or Studio VFX playback was reviewed by this track. All new implementation tests remain proposed; any separately produced offline lifecycle fixture has its own evidence scope and is not an engine certification.

The date follows the owner's local October 16 workday; source retrieval occurred October 17 UTC. Preserve approved locomotion, Theme089/Inked Steel and G-only control denial. Keep E-RIDE outside this vault expansion.

Related: [Earlier non-mesh direction](../../R6%20Production/Direction%20and%20VFX/INDEX.md) · [VFX specialist](../../../14%20Studio%20Production/Agents/VFX%20Production%20Specialist.md) · [Reference-first workflow](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)
