---
title: TextDirection — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/TextDirection.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TextDirection.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TextDirection

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TextDirection.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls the base text rendering direction for [TextLabel](../classes/TextLabel.md),
[TextButton](../classes/TextButton.md), and [TextBox](../classes/TextBox.md) instances.


Controls the base paragraph direction used when laying out text. Used by
[TextLabel.TextDirection](../classes/TextLabel.md), [TextButton.TextDirection](../classes/TextButton.md), and
[TextBox.TextDirection](../classes/TextBox.md), which default to [TextDirection.Auto](TextDirection.md).

[TextDirection.Auto](TextDirection.md) lets the Unicode Bidirectional Algorithm determine
the paragraph's base direction from the first strong directional character.
[TextDirection.LeftToRight](TextDirection.md) or [TextDirection.RightToLeft](TextDirection.md) pins the
base direction regardless of content, which is useful for mixed-script strings
where automatic detection would choose the wrong base.


## Items

### Auto

Automatically determines text direction from the first strong directional
character using the Unicode Bidirectional Algorithm.


**Value:** 0

### LeftToRight

Forces the paragraph base direction to left-to-right regardless of the
text content.


**Value:** 1

### RightToLeft

Forces the paragraph base direction to right-to-left regardless of the
text content.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
