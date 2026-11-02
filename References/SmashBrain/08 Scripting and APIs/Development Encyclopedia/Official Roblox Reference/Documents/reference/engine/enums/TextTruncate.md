---
title: TextTruncate — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/TextTruncate.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TextTruncate.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TextTruncate

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TextTruncate.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls the truncation of text when using the `TextTruncate` property.


Controls the truncation of text when using the `TextTruncate` property.


## Items

### None

Text is not truncated.


**Value:** 0

### AtEnd

Text is truncated at the end of the text; extra graphemes that cannot fit
into the space are replaced with `...`. Word boundaries are respected if
possible.

For example, if the control is between -> and <- like so:

`->Long text is truncated at the en<-d of the last complete word`

The text will be:

`Long text is truncated at the...`


**Value:** 1

### SplitWord

If the end of the line occurs in the middle of a word, the text is
truncated inside of that word. Extra graphemes that cannot fit into the
space are replaced with `...`.

For example, if the control is between -> and <- like so:

`->Long text is truncated at the en<-d of the last complete word`

The text will be:

`Long text is truncated at the en...`


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
