---
title: UITextSizeConstraint — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/UITextSizeConstraint.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UITextSizeConstraint.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# UITextSizeConstraint

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UITextSizeConstraint.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Ensures that the size of text rendered by certain [GuiObject](GuiObject.md) classes
lies within the range described by
[MaxTextSize](UITextSizeConstraint.md) and
[MinTextSize](UITextSizeConstraint.md).


A **UITextSizeConstraint** ensures that the size of text rendered by certain
[GuiObject](GuiObject.md) classes ([TextLabel](TextLabel.md), [TextButton](TextButton.md), or
[TextBox](https://create.roblox.com/docs/reference/engine/classes/TextBox.md%29) lies within the range described by
[MaxTextSize](UITextSizeConstraint.md) and
[MinTextSize](UITextSizeConstraint.md). It is meant to be used
alongside [TextLabel.TextScaled](TextLabel.md), which automatically scales text to
fill its containing object. Like other UI constraints, it is applied when
parented to the object to be constrained.

It's recommended that no values lower than 9 be used for
[MinTextSize](UITextSizeConstraint.md) property, otherwise text
may not be readable to most users.


**Inherits:** [UIConstraint](UIConstraint.md)

**Memory Category:** Instances

## Properties

### UITextSizeConstraint.MaxTextSize

The largest size in pixels the font is allowed to be.


This property indicates the largest size in pixels the font is allowed to
be. It defaults to 1000 pixels and must be set larger than or equal to the
[MinTextSize](UITextSizeConstraint.md) property.

If the affected [GuiObject](GuiObject.md) has its
[TextScaled](TextLabel.md) property set to true the text size
constrained by this property will scale dynamically with the container's
size. It will scale upwards with the GuiObject's size until the max size
is reached, at which point it will stay constant if the UI element
continues to grow.


**Type:** int

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UITextSizeConstraint.MinTextSize

The smallest size in pixels the font is allowed to be.


This property indicated the smallest size in pixels the font is allowed to
be. This value defaults to 1 pixel and must be set less than or equal to
[UITextSizeConstraint.MaxTextSize](UITextSizeConstraint.md).

If the affected [GuiObject](GuiObject.md) has its
[TextScaled](TextLabel.md) property set to true the text size
constrained by this property will scale dynamically with the container's
size. It will scale downwards with the GuiObject's size until the min size
is reached, at which point it will stay constant if the UI element
continues to shrink.


**Type:** int

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#uitextsizeconstraint) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
