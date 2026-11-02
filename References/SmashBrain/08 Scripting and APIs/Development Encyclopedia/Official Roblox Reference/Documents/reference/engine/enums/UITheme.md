---
title: UITheme — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/UITheme.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/UITheme.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# UITheme

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/UITheme.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Deprecated Studio UI color theme (`Light` or `Dark`).


A deprecated enum that previously represented the Studio UI color theme. It
was exposed through the `UI_Theme` property (also deprecated) and contained
[UITheme.Light](UITheme.md) and [UITheme.Dark](UITheme.md). The enum is retained only for
backward compatibility with existing plugins that reference it; it has no
effect. Use [Studio.Theme](../classes/Studio.md) to read or set the current
[StudioTheme](../classes/StudioTheme.md).


**Deprecation Message:** This enum refers to a deprecated setting and should not be used for new work.
Use `Class.Studio.Theme` (`Class.StudioTheme`) instead.


## Items

### Light

The light Studio UI color theme. Deprecated; has no effect.


**Value:** 0

**Tags:** ["Deprecated"]

**Deprecation Message:** This option is deprecated.


### Dark

The dark Studio UI color theme. Deprecated; has no effect.


**Value:** 1

**Tags:** ["Deprecated"]

**Deprecation Message:** This option is deprecated.

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
