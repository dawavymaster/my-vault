---
title: Folder — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Folder.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Folder.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Folder

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Folder.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A simple container used to hold and organize Roblox instances.


A simple container used to hold and organize Roblox instances. Unlike other
container classes like [Model](Model.md), a folder generally offers no additional
functionality. Folders behave the same way as folders in a computer file
system, meaning they can also be parented to each other.

#### Usage in UI Hierarchies

Each [Folder](Folder.md) in your UI hierarchy can define its own [UILayout](UILayout.md)
([UIListLayout](UIListLayout.md), [UIGridLayout](UIGridLayout.md), [UIPageLayout](UIPageLayout.md),
[UITableLayout](https://create.roblox.com/docs/reference/engine/classes/UITableLayout.md%29), or use a default position-based layout. For example,
you can set up a [Frame](Frame.md) with multiple [Folder](Folder.md) children, each
with a different [UILayout](UILayout.md) type. Additionally, [Folder](Folder.md) contents
are exempt from the effects of a [UILayout](UILayout.md) sibling.


**Inherits:** [Instance](Instance.md)

**Descendants:** [GeneratedFolder](GeneratedFolder.md)

**Memory Category:** Instances

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
