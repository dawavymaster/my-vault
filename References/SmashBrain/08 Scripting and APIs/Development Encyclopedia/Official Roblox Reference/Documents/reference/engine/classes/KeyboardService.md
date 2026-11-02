---
title: KeyboardService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/KeyboardService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/KeyboardService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# KeyboardService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/KeyboardService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Service that maintains keyboard state, [TextBox](TextBox.md) focus, and clipboard
access; scripts read keyboard input through [UserInputService](UserInputService.md) instead.


Exposes no members for use in scripts. [KeyboardService](KeyboardService.md) maintains
per-window keyboard state — which keys are held, [TextBox](TextBox.md) focus and
on-screen keyboard geometry, clipboard access, and key-code display strings —
that experiences read through [UserInputService](UserInputService.md) (for example
[UserInputService:IsKeyDown()](UserInputService.md) and
[UserInputService:GetKeysPressed()](https://create.roblox.com/docs/reference/engine/classes/UserInputService.md%29).


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service"]

**Memory Category:** Instances

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
