---
title: Hint — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Hint.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Hint.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Hint

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Hint.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A Hint is an object that creates a small black bar at the very top of the
screen with text.


A Hint is an object that creates a small black bar at the very top of the
screen with text. Its appearance cannot be customized in any way.

Notes:

- When a Hint is placed in the [Workspace](Workspace.md), it will be visible to
  everyone
- When placed under a player's [PlayerGui](PlayerGui.md), it will be visible only to
  that player
- Hints will render if placed in the [CoreGui](CoreGui.md)


**Inherits:** [Message](Message.md)

**Tags:** ["Deprecated"]

**Deprecation Message:** With the introduction of Roblox's GUI features hints have been deprecated and
`Class.TextLabel|TextLabels` should be used instead for new work. The
`Class.TextLabel` object offers a wide range of features for displaying and
customizing text that hints do not.


**Memory Category:** Instances

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
