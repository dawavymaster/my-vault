---
title: Message — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Message.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Message.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Message

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Message.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Fills the entire screen with a semi-transparent grey background, with centered
text in the middle of the screen.


Fills the entire screen with a semi-transparent grey background, with centered
text in the middle of the screen.

Messages will not display if the [Message.Text](Message.md) field is empty.


**Inherits:** [Instance](Instance.md)

**Descendants:** [Hint](Hint.md)

**Tags:** ["Deprecated"]

**Deprecation Message:** With the introduction of Roblox's GUI features hints have been deprecated and
`Class.TextLabel|TextLabels` should be used instead for new work. The
`Class.TextLabel` object offers a wide range of features for displaying and
customizing text that messages do not.


**Memory Category:** Instances

## Properties

### Message.Text

Sets the text of a [Message](Message.md) or [Hint](Hint.md).


Sets the text of a [Message](Message.md) or [Hint](Hint.md).

A [Message](Message.md) will be invisible if its [Message.Text](Message.md) property
is blank, however the black bar of a [Hint](Hint.md) will remain visible.


**Type:** string

**Deprecation Message:** `Class.Message|Messages` and `Class.Hint|Hints` have been deprecated;
`Class.TextLabel|TextLabels` should be used instead in new work.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20J-M.md#message) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
