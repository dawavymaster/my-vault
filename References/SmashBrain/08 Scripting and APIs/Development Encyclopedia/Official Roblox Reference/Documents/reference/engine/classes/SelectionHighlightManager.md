---
title: SelectionHighlightManager — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/SelectionHighlightManager.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SelectionHighlightManager.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SelectionHighlightManager

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SelectionHighlightManager.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Studio service that draws selection outline highlights for the local user's
selection and for Team Create collaborators' selections.


Studio-only service; not intended for experience scripts. Manages the
selection outline highlights shown in the viewport. It tracks the
[Selection](Selection.md) service and, for each selected instance, creates a highlight
with color and thickness matching the current selection style. Highlights are
applied to [PVInstance](PVInstance.md) objects (excluding the [Workspace](Workspace.md) itself)
and recurse into [Folder](Folder.md) and [BasePart](BasePart.md) containers that have
highlightable descendants; selected [GuiBase2d](GuiBase2d.md) UI objects are outlined
with a drawn rectangle.

In Team Create, the service also renders other collaborators' selections using
each collaborator's assigned color, and removes them when a collaborator goes
idle or when a user toggles collaborator selection highlights off.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service"]

**Memory Category:** Instances

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
