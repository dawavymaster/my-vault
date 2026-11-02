---
title: Flag — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Flag.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Flag.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Flag

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Flag.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The Flag object helps you make 'capture the flag' style games.


The Flag is a unit spawned with a [FlagStand](FlagStand.md) object, and will respawn
when captured. When a player touches this object's Handle, which must be a
child of the Flag object, which is a Part named "Handle", the flag will be
added to the player's backpack and will appear in their hand. A player cannot
select other weapons while carrying a flag, and can drop the flag at anytime
by pressing "Backspace" on the keyboard. If the player carrying a flag steps
onto another FlagStand of a different team color, the flag will be removed
from the player's backpack and a point will be added to the user's
leaderstats, if provided. The flag will then regenerate at the originating
flag stand.


**Inherits:** [Tool](Tool.md)

**Tags:** ["Deprecated"]

**Deprecation Message:** The `Class.Flag` and `Class.FlagStand` objects were created to allow
developers to make 'capture the flag' style games quickly. However they have
been deprecated and developers are advised to design their own systems which
will be more flexible and reliable.


**Memory Category:** BaseParts

## Properties

### Flag.TeamColor

The [Team](Team.md) this flag is for. Corresponds with the TeamColors in the
[Teams](Teams.md) service.


The [Team](Team.md) this flag is for. Corresponds with the TeamColors in the
[Teams](Teams.md) service.

The [Flag](Flag.md) and [FlagStand](FlagStand.md) objects were created to allow
developers to make 'capture the flag' style games quickly.


**Type:** BrickColor

**Deprecation Message:** This property was a part of the now deprecated `Class.Flag` service. It
should not be used in new work.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "Input"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20D-F.md#flag) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
