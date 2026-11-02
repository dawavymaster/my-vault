---
title: "Forge runtime contracts and the scale overload discrepancy"
tags: [research, vfx, authoring-tools, ai-workflow]
date: 2026-10-16
status: researched-guidance
implementation: false
---

# Forge runtime contracts and the scale overload discrepancy

Related: [Authoring tools index](INDEX.md) · [VFX Production Specialist](../../../14%20Studio%20Production/Agents/VFX%20Production%20Specialist.md)

## Public interface is not installed behavior
The current public runtime was pinned to commit `f3faf4f42ce4e87d9748c3ac4763e2cc039a0512`, returned by GitHub's commit endpoint during this research. Its package metadata reports version 2.4.0. The creator's usage guide describes client initialization and emission, while the public declarations include per-emission completion and clearing alongside broader module lifecycle operations. Treat those as upstream contracts to compare with the place's own module, not permission to replace its existing startup path. [Usage guide](https://docs.zilibobi.dev/vfx-forge/module/usage/), [pinned declarations](https://github.com/zilibobi/forge-vfx/blob/f3faf4f42ce4e87d9748c3ac4763e2cc039a0512/index.d.ts).

The distinction between a single effect ending and the entire service shutting down matters. A cinematic cancellation should own only its effects and pending callbacks. It should not stop the shared visual system for every character. A completion signal also does not prove that the combat outcome was accepted, that a camera was restored, or that every unrelated presentation object was removed. Those remain responsibilities of the game's orchestration layer.

## A concrete source discrepancy
The declaration file advertises an emission overload taking a scale number before the instances. In the pinned implementation, `api.emit` passes that number to `fullEmit`; the latter accepts a scale parameter but calls `effects.emit(depth, ...)` without using or forwarding that parameter. This is a narrow static observation of the inspected source path. It is not a claim that the owner's local runtime has the same code, and no scaling experiment was run. [Pinned initialization and dispatch source](https://raw.githubusercontent.com/zilibobi/forge-vfx/f3faf4f42ce4e87d9748c3ac4763e2cc039a0512/src/init.luau).

The practical consequence is to withhold the promise that the overload scales an effect. A future compatibility exercise should measure one known effect's bounds before and after using the exact locally supported operation, and compare a separate explicit resize operation if present. Do not stack repeated resize mutations on one shared template, because a measurement then mixes the intended factor with earlier edits. Preserve a baseline and record what changed. The question is observable geometry and particle extent, not whether a function call returned without an error.

## Replication examples require a game contract
The creator's basic replication page demonstrates server-to-client dispatch through a method name. It is a teaching example, not SMASH's complete authorization model. Roblox's security guidance requires server validation when clients request changes to shared state. A proposed production adapter should expose a small approved effect vocabulary, validate identifiers and parameters, and let accepted combat events decide outcomes. It must never turn an arbitrary client method string into permission to manipulate the game's presentation or other players. [Forge example](https://docs.zilibobi.dev/vfx-forge/module/examples/basic_replication/), [Roblox boundary guidance](https://create.roblox.com/docs/scripting/security/client-server-boundary).

Choose delivery semantics from what losing a cue would mean. A fleeting decorative spark and the start or end of a cinematic interaction do not have the same reliability needs. Keep camera release and control restoration in the authoritative lifecycle contract instead of depending on an optional visual packet. Ordinary moves must preserve the G-only control-denial rule even if a Forge effect can visually resemble a cage or chain.

## Minimal future acceptance test
After a current-module read-only comparison, create a disposable authorized fixture with one simple effect. Observe a normal finish, a cancellation during playback and a second playback after cancellation. Record surviving instances, running callbacks and the returned handle's actual shape. Then add one representation at a time. This sequence tests the required contract without assuming the whole advertised catalog works. The present research contributes source evidence and a specific suspected mismatch; it supplies no runtime certification or ready-to-run patch.

## Source record

- [Pinned declarations](https://github.com/zilibobi/forge-vfx/blob/f3faf4f42ce4e87d9748c3ac4763e2cc039a0512/index.d.ts) — Public signatures read, not executed.
- [Pinned implementation](https://raw.githubusercontent.com/zilibobi/forge-vfx/f3faf4f42ce4e87d9748c3ac4763e2cc039a0512/src/init.luau) — Static dispatch trace identifies unused scale parameter.
- [Creator usage guide](https://docs.zilibobi.dev/vfx-forge/module/usage/) — Client setup and completion description; text read.
- [Creator replication example](https://docs.zilibobi.dev/vfx-forge/module/examples/basic_replication/) — Example dispatch examined; no code adopted.
- [Roblox client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary) — Validation principles; text read.

## Connected production questions

- [VFXForge identity and capability evidence matrix](VFXForge%20identity%20and%20capability%20evidence%20matrix.md) — Keeps local, publisher and upstream evidence distinct.
- [Interrupted effect endings as authored states](../../../03%20VFX/Cinematic%20Atlas/VFX%20and%20AI/Interrupted%20effect%20endings%20as%20authored%20states.md) — Cancellation must produce a deliberate ending.
- [Effect manifests with stable identifiers and explicit units](../../../03%20VFX/Cinematic%20Atlas/VFX%20and%20AI/Effect%20manifests%20with%20stable%20identifiers%20and%20explicit%20units.md) — Use bounded identifiers instead of arbitrary tool methods.
- [VFX deep dive](../../../03%20VFX/Production%20Guides/VFX%20deep%20dive.md) — Contains historical live-module evidence that must remain dated.

*Research only. No live application changes, installations, purchases, new effect generation or runtime tests were performed in this authoring-tools pass.*
