---
title: MouseService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/MouseService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MouseService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# MouseService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MouseService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Engine service that manages mouse cursor rendering, mouse lock behavior, the
cursor-icon stack, delta sensitivity, and mouse position, delta, and button
tracking.


Not accessible from scripts (`Input` security). [MouseService](MouseService.md) manages
the mouse cursor and mouse input state — cursor rendering (software cursors
drawn by the engine and hardware cursors drawn by the operating system), mouse
lock behavior, the contextual cursor-icon stack, mouse delta sensitivity, and
tracking of the current mouse position, delta, and button state.

[UserInputService](UserInputService.md) delegates its mouse-related members — such as
[MouseBehavior](UserInputService.md),
[MouseIcon](UserInputService.md),
[MouseIconEnabled](UserInputService.md), and
[MouseDeltaSensitivity](UserInputService.md) — to this
service.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Instances

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
