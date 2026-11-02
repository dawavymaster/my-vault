---
title: GetTextBoundsParams — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/GetTextBoundsParams.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GetTextBoundsParams.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# GetTextBoundsParams

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GetTextBoundsParams.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Use with [TextService:GetTextBoundsAsync()](TextService.md) to measure the size of text.


Pass this instance to [TextService:GetTextBoundsAsync()](TextService.md) to measure the
size of text.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotReplicated"]

**Memory Category:** Instances

**Code Samples:** ["TextService-GetTextBoundsAsync-1"]

## Properties

### GetTextBoundsParams.Font

The [Font](../datatypes/Font.md) of the text being measured.


The [Font](../datatypes/Font.md) of the text being measured. Corresponds to the
[TextLabel.FontFace](TextLabel.md) property on text objects.

Not to be confused with [Font](../enums/Font.md). This is an object that you can create
using [Font.new()](../datatypes/Font.md).


**Type:** Datatype.Font

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### GetTextBoundsParams.RichText

Determines whether the measured text is interpreted using rich text
markup.


Determines whether the text being measured is interpreted using
[rich text](../../../ui/rich-text.md) markup. Corresponds to the
[TextLabel.RichText](TextLabel.md) property on text objects.

By default, the value is `false`, meaning the
[GetTextBoundsParams.Text](GetTextBoundsParams.md) string is measured verbatim. When set to
`true`, rich text formatting tags in the string are parsed rather than
measured as literal characters, so the returned bounds reflect the styled
text.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### GetTextBoundsParams.Size

The size of the text being measured.


The size of the text that is being measured. Corresponds to the
[TextLabel.TextSize](TextLabel.md) property.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### GetTextBoundsParams.Text

The text being measured.


The text being measured.


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### GetTextBoundsParams.Width

The width of the container for line breaking.


The width of the container for line breaking. By default, the value is 0,
which means no line breaking will be performed. You can set it to the
width of the container that you'll be putting the text into.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20G-I.md#gettextboundsparams) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
