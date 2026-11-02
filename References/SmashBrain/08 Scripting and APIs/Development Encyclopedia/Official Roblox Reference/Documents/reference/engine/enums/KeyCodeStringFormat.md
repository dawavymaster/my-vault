---
title: KeyCodeStringFormat — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/KeyCodeStringFormat.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/KeyCodeStringFormat.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# KeyCodeStringFormat

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/KeyCodeStringFormat.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Determines the string format returned by
[UserInputService:GetStringForKeyCode()](../classes/UserInputService.md).


This enum is used with [UserInputService:GetStringForKeyCode()](../classes/UserInputService.md) to
control how the returned key string is formatted. The `Abbreviated` option
provides shortened labels suitable for compact UI elements such as keybind
hints, tooltips, or on-screen button prompts where space is limited.


## Items

### Default

Default behavior which returns the full key string, for example
`"LeftControl"`, `"Backspace"`, or `"Escape"`.


**Value:** 0

### Abbreviated

Returns a shortened key string when available, for example `"LCtrl"`,
`"Bksp"`, or `"Esc"`.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
