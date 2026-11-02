---
title: FileSystemWalkMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/FileSystemWalkMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/FileSystemWalkMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# FileSystemWalkMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/FileSystemWalkMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls whether `FileSystemService:Walk()` descends into
subdirectories.


Controls whether `FileSystemService:Walk()` traverses only the immediate
entries of the target directory or also descends recursively into
subdirectories. Pass one of these values as the `mode` argument to `Walk`;
when `mode` is omitted the method defaults to
[FileSystemWalkMode.NonRecursive](FileSystemWalkMode.md).


## Items

### NonRecursive

Visits only the immediate entries of the specified directory, without
descending into subdirectories.


**Value:** 0

### Recursive

Visits all entries in the specified directory and all of its
subdirectories, incrementing the iterator's `Depth` field for each level
descended.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
