---
title: FileMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/FileMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/FileMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# FileMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/FileMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls whether `FileSystemService` normalizes line endings when
reading or writing files.


The `FileMode` enum is passed to `FileSystemService:ReadFile()` and
`FileSystemService:WriteFile()` to control line-ending handling.
[FileMode.Text](FileMode.md) normalizes `\r\n` sequences to `\n` on both read and
write, ensuring consistent cross-platform behavior when working with text
content. [FileMode.Binary](FileMode.md) performs no transformation, preserving every
byte exactly as stored on disk.


## Items

### Binary

Reads or writes raw bytes with no line-ending transformation, preserving
all characters exactly as stored on disk.


**Value:** 0

### Text

Reads or writes file content with `\r\n` sequences normalized to `\n`,
ensuring consistent line endings across platforms.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
