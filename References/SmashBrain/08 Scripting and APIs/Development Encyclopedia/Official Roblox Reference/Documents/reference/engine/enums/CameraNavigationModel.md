---
title: CameraNavigationModel — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/CameraNavigationModel.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CameraNavigationModel.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CameraNavigationModel

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CameraNavigationModel.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Determines the camera navigation paradigm used in the Roblox Studio editor
viewport.


The **CameraNavigationModel** enum selects the camera navigation paradigm for
the Roblox Studio editor viewport. It is used by the
[Studio.CameraNavigationModel](../classes/Studio.md) property to choose between the classic
Roblox navigation model ([CameraNavigationModel.Roblox](https://create.roblox.com/docs/reference/engine/enums/CameraNavigationModel.md%29) and an
industry-standard model ([CameraNavigationModel.IndustryCompatible](https://create.roblox.com/docs/reference/engine/enums/CameraNavigationModel.md%29) that
matches conventions found in other professional 3D applications.

[Studio.CameraNavigationModel](../classes/Studio.md) defaults to
[CameraNavigationModel.Roblox](CameraNavigationModel.md).


## Items

### Roblox

Classic Roblox Studio camera navigation model with linear zoom and
focus-locked orbiting; the default value.


**Value:** 0

### IndustryCompatible

Camera navigation model that follows industry-standard 3D application
conventions, with non-linear zoom and simultaneous WASD-plus-orbit
movement.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
