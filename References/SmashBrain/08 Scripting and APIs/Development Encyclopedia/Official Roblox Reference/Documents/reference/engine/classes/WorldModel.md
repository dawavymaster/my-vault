---
title: WorldModel — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/WorldModel.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/WorldModel.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# WorldModel

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/WorldModel.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Extends limited physics to its children.


When parented to a [ViewportFrame](ViewportFrame.md), `WorldModel` extends limited physics
for its children on to that [ViewportFrame](ViewportFrame.md). For example,
[BaseParts](BasePart.md) that are parented to the `WorldModel` can be
animated and spatially queried (for example by raycasts) but those parts are
**not** simulated. Furthermore, you can put [Humanoid](Humanoid.md) characters in the
`WorldModel` and their joints will be set up correctly for animation.

`WorldModel` also exposes the
[UseWorkspaceCollisionGroups](WorldModel.md)
property to determine whether it uses [Workspace](Workspace.md) collision groups or
its own independent collision groups for queries.

To avoid possible performance issues, make sure to only create `WorldModels`
when you want to show them and to delete `WorldModels` that are currently not
in use.


**Inherits:** [WorldRoot](WorldRoot.md)

**Memory Category:** BaseParts

## Properties

### WorldModel.UseWorkspaceCollisionGroups

Determines whether this `WorldModel` uses [Workspace](Workspace.md) collision
groups or its own independent collision groups for queries.


When `false` (default), this `WorldModel` uses its own collision groups
for all collision-related behavior.

When `true`, this `WorldModel` uses [Workspace](Workspace.md) collision groups.
Additionally, the collision group state of this `WorldModel` can continue
to be modified.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#worldmodel) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
