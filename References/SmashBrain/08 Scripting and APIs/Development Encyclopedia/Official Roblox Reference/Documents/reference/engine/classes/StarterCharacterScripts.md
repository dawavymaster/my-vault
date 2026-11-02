---
title: StarterCharacterScripts — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/StarterCharacterScripts.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StarterCharacterScripts.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# StarterCharacterScripts

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StarterCharacterScripts.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Stores instances to be parented to a player's character when it spawns.


The [StarterCharacterScripts](StarterCharacterScripts.md) container stores scripts to be parented to
a player's [Player.Character](Player.md) when it spawns. Unlike scripts stored in
the [StarterPlayerScripts](StarterPlayerScripts.md) folder, these scripts will not persist when
the character respawns.

If a [LocalScript](LocalScript.md) named `Animate`, `Sound`, or `Health` is placed in
this container, it will replace the default script that manages character
animations, character sounds, and character health regeneration respectively.


**Inherits:** [StarterPlayerScripts](StarterPlayerScripts.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Instances

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
