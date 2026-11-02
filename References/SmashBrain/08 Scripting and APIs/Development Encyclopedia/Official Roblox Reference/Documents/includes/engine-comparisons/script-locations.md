---
title: include — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: includes/engine-comparisons/script-locations.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/includes/engine-comparisons/script-locations.md
license: CC-BY-4.0 prose; MIT code samples
---

# include

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/includes/engine-comparisons/script-locations.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

Location | Description
:--- | :---
[Workspace](../../reference/engine/classes/Workspace.md) | Represents the game's 3D world. Can run server scripts that attach directly to objects and control their behavior.
[ReplicatedFirst](../../reference/engine/classes/ReplicatedFirst.md) | Contains objects that replicate to the client before anything else. This location is ideal for the absolute minimum set of objects and client scripts necessary to display a loading screen.
[ReplicatedStorage](../../reference/engine/classes/ReplicatedStorage.md) | Contains objects that are replicated to both the client and the server. This location is ideal for `Scripts` with a [RunContext](../../reference/engine/classes/BaseScript.md) of `Client`, client `ModuleScripts`, and `ModuleScripts` that you want to use on both the server and the client. `LocalScripts` do not run from this location.
[ServerScriptService](../../reference/engine/classes/ServerScriptService.md) | Contains server scripts. This location is ideal for scripts that need to access server-side functionality or objects, such as game logic and cloud storage.
[ServerStorage](../../reference/engine/classes/ServerStorage.md) | Contains server-side objects. This location is ideal for large objects that don't need to be immediately replicated to clients when they join a game. Scripts do not run from this location, but you can store server-side `ModuleScripts` here.
[StarterPlayer](../../reference/engine/classes/StarterPlayer.md) ⟩ [StarterCharacterScripts](../../reference/engine/classes/StarterCharacterScripts.md) | Contains `LocalScripts` that run when the character spawns.
[StarterPlayer](../../reference/engine/classes/StarterPlayer.md) ⟩ [StarterPlayerScripts](../../reference/engine/classes/StarterPlayerScripts.md) | Contains `LocalScripts` that run when the player joins the game.
[StarterGui](../../reference/engine/classes/StarterGui.md) | Contains GUI elements that the client displays when it loads the game. `LocalScripts` can run from this location.
[StarterPack](../../reference/engine/classes/StarterPack.md) | Generally only contains `Tools`, but can also include `LocalScripts` for setting up player backpacks.

Related: [Subject index](../../../Indexes/includes.md) · [Reference home](../../../INDEX.md)
