---
title: AdPortal — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/AdPortal.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AdPortal.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AdPortal

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AdPortal.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A portal that teleports players to a sponsored experience as part of immersive
ads.


An `AdPortal` is an instance that must be parented to a [Part](Part.md) —
attempting to parent it elsewhere throws an error. When added to the data
model, it registers itself with [AdService](AdService.md) to be served portal ads on
rotation, and it uses a child [AdGui](AdGui.md) to display the current ad's banner
image and destination label above the portal.

When the local player's character touches the parent part, the portal
teleports that player to the sponsored experience associated with the
currently served ad. The portal only teleports while it is valid and has been
served an ad with a destination place (see [AdPortal.Status](https://create.roblox.com/docs/reference/engine/classes/AdPortal.md%29).


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

## Properties

### AdPortal.PortalInvalidReason

A creator-facing message explaining why the portal is currently invalid,
if it is.


Holds a human-readable explanation of why the [AdPortal](AdPortal.md) is not in a
valid, servable state. When the portal passes validation the value is an
empty string; when validation fails it is populated with the specific
reason reported by the portal's validator, such as an unsuitable parent or
a misconfigured child [AdGui](AdGui.md).

This property is read-only and defaults to an empty string (`""`). It is
intended for surfacing configuration problems to creators in Studio.


**Type:** string

**Tags:** ["ReadOnly", "NotReplicated", "NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Monetization"]

### AdPortal.Status

Indicates whether the portal is currently active and able to teleport
players.


Reports the portal's current [AdUnitStatus](../enums/AdUnitStatus.md). The value is
[AdUnitStatus.Active](../enums/AdUnitStatus.md) only when the portal has passed validation and
has been served an ad with a valid destination place; in every other case
it is [AdUnitStatus.Inactive](../enums/AdUnitStatus.md).

A newly created portal reports [AdUnitStatus.Inactive](../enums/AdUnitStatus.md), because its
destination place is unset (`0`) until the ad service fills the portal
with an ad — the portal cannot become [AdUnitStatus.Active](../enums/AdUnitStatus.md), and
therefore cannot teleport, until that happens. This property is read-only.


**Type:** AdUnitStatus

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Monetization"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#adportal) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
