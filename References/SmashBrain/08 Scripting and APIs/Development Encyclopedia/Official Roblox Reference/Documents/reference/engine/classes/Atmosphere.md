---
title: Atmosphere — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Atmosphere.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Atmosphere.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Atmosphere

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Atmosphere.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The [Atmosphere](Atmosphere.md) object pushes Roblox closer toward realistic
environments where sunlight scatters in different ways depending on density
and other air particle properties.


Fog properties are hidden when Lighting contains an Atmosphere object.

The **Atmosphere** object pushes Roblox closer toward realistic environments
where sunlight scatters in different ways depending on density and other air
particle properties. It simulates real-world "aerial perspective" and lets you
control light transmission from the background sky through distant objects.
Furthermore, it controls haze and glare conditions, letting you tune a perfect
sunset, foggy afternoon, and more.

See also:

- [Atmospheric Effects](../../../environment/atmosphere.md) for property
  comparisons and example environments.
- [Skybox](../../../environment/skybox.md) for how to change the default
  skybox for games and customize the lighting.
- [Post-Processing Effects](../../../environment/post-processing-effects.md)
  for how post-processing effects can quickly improve a game's visuals with a
  variety of customizable filters.


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

## Properties

### Atmosphere.Color

Changes the [Atmosphere](Atmosphere.md) hue for subtle environmental moods.


A [Color3](../datatypes/Color3.md) value which changes the [Atmosphere](Atmosphere.md) hue for
subtle environmental moods. This is best combined with increased
[Atmosphere.Haze](Atmosphere.md) to expand the visible effect.


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

### Atmosphere.Decay

When used with increased [Atmosphere.Haze](Atmosphere.md) and
[Atmosphere.Glare](Atmosphere.md), defines the hue of the [Atmosphere](Atmosphere.md) away
from the sun, gradually falling off from [Atmosphere.Color](Atmosphere.md) towards
this value.


Defines the hue of the [Atmosphere](Atmosphere.md) away from the sun, gradually
falling off from [Atmosphere.Color](Atmosphere.md) towards this value. Must be used
with [Atmosphere.Haze](Atmosphere.md) and [Atmosphere.Glare](Atmosphere.md) levels higher
than 0 to see any effect.


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

### Atmosphere.Density

Defines the amount of particles in the [Atmosphere](Atmosphere.md) and essentially
controls how much in-game objects/terrain will be obscured by them.


Defines the amount of particles in the air. The higher the density, the
more particles and the more in-game objects/terrain will be obscured by
them. Note that density does not **directly** affect the skybox &mdash; it
merely affects in-game objects/terrain and visibility of the skybox
through them.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

### Atmosphere.Glare

When used with increased [Atmosphere.Haze](Atmosphere.md), specifies the glow/glare
of the [Atmosphere](Atmosphere.md) around the sun. More glare results in an
increased effect of sunlight cast onto the sky and world.


Specifies the glow/glare of the [Atmosphere](Atmosphere.md) around the sun. More
glare results in an increased effect of sunlight cast onto the sky and
world. Must be used with a [Atmosphere.Haze](Atmosphere.md) level higher than 0 to
see any effect.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

### Atmosphere.Haze

Defines the haziness of the [Atmosphere](Atmosphere.md) with a visible effect both
above the horizon and into the distance.


Defines the haziness of the [Atmosphere](Atmosphere.md) with a visible effect both
above the horizon and into the distance. This can be combined with
[Atmosphere.Color](Atmosphere.md) to create environmental moods, like a grey tint
for a polluted alien planet.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

### Atmosphere.Offset

Controls how light transmits between the camera and the sky background.


Controls how light transmits between the camera and the sky background.
Increase this value to create a horizon silhouette against the sky or
reduce it to blend distant objects into the sky for an endless and
seamless open world.

Offset should be balanced against [Atmosphere.Density](Atmosphere.md) and carefully
tested in your place. A low offset may cause "ghosting" where the skybox
can be seen through objects/terrain. This can be corrected by increasing
the offset, which more clearly silhouettes distant objects/terrain against
the sky, but too much offset may reveal level-of-detail "popping" for far
distant terrain and meshes.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#atmosphere) — 6 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
