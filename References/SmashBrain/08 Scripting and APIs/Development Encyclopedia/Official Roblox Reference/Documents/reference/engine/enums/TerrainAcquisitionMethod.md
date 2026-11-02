---
title: TerrainAcquisitionMethod — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/TerrainAcquisitionMethod.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TerrainAcquisitionMethod.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TerrainAcquisitionMethod

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TerrainAcquisitionMethod.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes how terrain in a place was originally created or last substantially
modified.


Describes how the terrain in a place was originally created or last
substantially modified. This value is stored on the `AcquisitionMethod`
property of [Terrain](../classes/Terrain.md) and is updated automatically by the engine
whenever terrain changes.


## Items

### None

No terrain is present, or terrain acquisition method has not been
recorded.


**Value:** 0

### Legacy

Terrain was deserialized from a place file that predates
acquisition-method tracking.


**Value:** 1

### Template

Terrain was loaded from a Studio place template.


**Value:** 2

### Generate

Terrain was created using the Studio terrain generator.


**Value:** 3

### Import

Terrain was created by importing a heightmap or colormap image via the
Studio terrain importer.


**Value:** 4

### Convert

Terrain was created by converting legacy smooth terrain from an older
place format.


**Value:** 5

### EditAddTool

Terrain was created or last modified using the Studio terrain editor's Add
tool.


**Value:** 6

### EditSeaLevelTool

Terrain was created or last modified using the Studio terrain editor's Sea
Level tool.


**Value:** 7

### EditReplaceTool

Terrain was created or last modified using the Studio terrain editor's
Replace tool.


**Value:** 8

### RegionFillTool

Terrain was created or last modified using the Studio terrain editor's
Fill region tool.


**Value:** 9

### RegionPasteTool

Terrain was created or last modified by pasting a previously copied
terrain region in the Studio terrain editor.


**Value:** 10

### Other

Terrain was created or modified by an untracked method, such as a
third-party plugin.


**Value:** 11

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
