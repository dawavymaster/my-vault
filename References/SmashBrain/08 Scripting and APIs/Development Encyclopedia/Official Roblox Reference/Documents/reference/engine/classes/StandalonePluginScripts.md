---
title: StandalonePluginScripts — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/StandalonePluginScripts.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StandalonePluginScripts.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# StandalonePluginScripts

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StandalonePluginScripts.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A container for [Scripts](Script.md) that run only in the standalone plugin
[DataModel](DataModel.md) at Roblox Studio startup.


**StandalonePluginScripts** is a container of [Scripts](Script.md) to be run
in a standalone plugin [DataModel](DataModel.md) when Roblox Studio starts (it is not
useful outside the context of plugins). When a place to be edited is loaded in
Roblox Studio, scripts inside this container are not run.

#### Limited Functionality and Availability

Functionality of this class may be enabled or disabled without notice. Before
using it, verify that it works as expected before continuing with further
work.


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
