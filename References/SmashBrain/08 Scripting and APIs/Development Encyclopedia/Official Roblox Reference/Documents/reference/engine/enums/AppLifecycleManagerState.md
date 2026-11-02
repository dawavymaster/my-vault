---
title: AppLifecycleManagerState — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AppLifecycleManagerState.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AppLifecycleManagerState.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AppLifecycleManagerState

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AppLifecycleManagerState.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the current lifecycle state of the Roblox application as reported by
`AppLifecycleObserverService:GetCurrentState()`.


Reports the application lifecycle state returned by
`AppLifecycleObserverService:GetCurrentState()` and related events.
Transitions follow [AppLifecycleManagerState.Detached](AppLifecycleManagerState.md) →
[AppLifecycleManagerState.Active](AppLifecycleManagerState.md) →
[AppLifecycleManagerState.Inactive](AppLifecycleManagerState.md) →
[AppLifecycleManagerState.Hidden](AppLifecycleManagerState.md) →
[AppLifecycleManagerState.Detached](AppLifecycleManagerState.md); intermediate states are traversed
automatically when the application jumps between non-adjacent states.


## Items

### Detached

The application has not yet started or is shutting down. This is the
initial state before the lifecycle manager is created and the final state
entered during application termination.


**Value:** 0

### Active

The application is in the foreground and has input focus. This is the
normal running state where the user is actively interacting with the
experience.


**Value:** 1

### Inactive

The application is visible but does not have input focus. On iOS this
occurs during transitions such as incoming calls or notification center
pull-down; on macOS it corresponds to the application resigning active
status.


**Value:** 2

### Hidden

The application is fully in the background and not visible to the user. On
mobile platforms this corresponds to the app being backgrounded; on
desktop it corresponds to the window being minimized or fully occluded.


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
