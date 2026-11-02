---
title: RtlTextSupport — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/RtlTextSupport.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/RtlTextSupport.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# RtlTextSupport

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/RtlTextSupport.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls whether right-to-left text rendering is enabled for the experience.


Determines how [StarterGui](../classes/StarterGui.md) handles bidirectional text layout across the
experience. Right-to-left (RTL) support allows UI text to flow from right to
left, which is the natural reading direction for scripts such as Arabic and
Hebrew. When set to [RtlTextSupport.Default](RtlTextSupport.md) or
[RtlTextSupport.Enabled](RtlTextSupport.md), text-bearing UI elements correctly display
these scripts, including proper text alignment and character ordering. Setting
the property to [RtlTextSupport.Disabled](RtlTextSupport.md) forces all text to render
left-to-right regardless of the script's natural direction.

The [StarterGui.RtlTextSupport](../classes/StarterGui.md) property defaults to
[RtlTextSupport.Default](RtlTextSupport.md).


## Items

### Default

Enables RTL text support using the engine's default behavior.


**Value:** 0

### Disabled

Disables RTL text support, forcing all text to render left-to-right.


**Value:** 1

### Enabled

Explicitly enables RTL text support for right-to-left scripts such as
Arabic and Hebrew.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
