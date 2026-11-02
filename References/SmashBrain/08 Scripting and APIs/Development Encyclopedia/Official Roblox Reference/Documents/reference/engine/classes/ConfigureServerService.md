---
title: ConfigureServerService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ConfigureServerService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ConfigureServerService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ConfigureServerService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ConfigureServerService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Configures a server's [DataModel](DataModel.md) for a place session during game-server
startup.


Internal-only service; not accessible from scripts and exposes no scriptable
properties, methods, events, or callbacks. Configures a [DataModel](DataModel.md) for
a place session and starts it running on the game server. During server
startup it applies incoming join settings (place and universe identifiers,
matchmaking context, players, localization, voice and avatar-chat options, and
similar values), then either starts the [RunService](RunService.md) so simulation and
scripts begin, or loads the place without running it for editing and other
non-play sessions.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service"]

**Memory Category:** Instances

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
