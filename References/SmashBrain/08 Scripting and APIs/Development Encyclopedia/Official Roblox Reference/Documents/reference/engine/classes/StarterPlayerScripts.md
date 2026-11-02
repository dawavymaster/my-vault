---
title: StarterPlayerScripts — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/StarterPlayerScripts.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StarterPlayerScripts.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# StarterPlayerScripts

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StarterPlayerScripts.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A container for objects to be copied to a Player's PlayerScripts when they
join a game.


[StarterPlayerScripts](StarterPlayerScripts.md) is a container object located within the
[StarterPlayer](StarterPlayer.md) service. It can contain [LocalScripts](LocalScript.md)
and other objects to be copied to the [PlayerScripts](PlayerScripts.md) container once
when a [Player](Player.md) joins the game. For example, if you want to create
special effects on the client when certain conditions are met, you can place a
[LocalScript](LocalScript.md) within this container to do that.

When an experience is run, this object will also house the default
multi-platform Roblox control scripts for the camera and character. If
[LocalScripts](LocalScript.md) named `CameraScript` or `ControlScript` are
placed within this container, they will **replace** the Roblox defaults for
those scripts respectively. If desired, you can add empty
[LocalScripts](LocalScript.md) for each of these to disable them altogether;
this is useful for experiences that do not follow the typical control
paradigms of a Roblox experience.


**Inherits:** [Instance](Instance.md)

**Descendants:** [StarterCharacterScripts](StarterCharacterScripts.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Instances

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
