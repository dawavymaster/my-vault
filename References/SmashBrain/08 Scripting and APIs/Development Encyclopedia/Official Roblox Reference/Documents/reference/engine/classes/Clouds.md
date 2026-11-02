---
title: Clouds — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Clouds.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Clouds.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Clouds

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Clouds.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Renders realistic clouds that drift slowly across the sky.


The **Clouds** object renders realistic clouds that drift slowly across the
sky. Both cloud cover and density can be adjusted, as well as cloud color to
achieve atmospheres like stormy skies, moody sunsets, alien worlds, etc.

See the <a href="../../../environment/clouds.md">Dynamic Clouds</a> article
for a summary of properties and expected results.


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

## Properties

### Clouds.Color

Controls the material color of cloud particles.


This property controls the material color of cloud particles. However,
cloud color is influenced by several [Lighting](Lighting.md) and
[Atmosphere](Atmosphere.md) properties, so it is not intended as a dedicated
property to simulate colored sunsets, sunrises, etc.

See the <a href="../../../environment/clouds.md">Dynamic Clouds</a>
article for a summary of properties and expected results.


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

### Clouds.Cover

Defines the cloud cover within the overall skyscape layer.


This property defines the cloud cover within the overall skyscape layer.
Valid range is from 0 to 1 (sparse cloud cover to full cloud cover).

See the <a href="../../../environment/clouds.md">Dynamic Clouds</a>
article for a summary of properties and expected results.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

### Clouds.Density

Controls the particulate density of clouds.


This property controls the particulate density of clouds (the proportion
of airborne water vapor particles at full cloud cover).

See the <a href="../../../environment/clouds.md">Dynamic Clouds</a>
article for a summary of properties and expected results.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

### Clouds.Enabled

Toggles rendering of the [Clouds](Clouds.md) object.


This property toggles rendering of the [Clouds](Clouds.md) object. Useful for
toggling on/off different [Clouds](Clouds.md) objects that exist in the same
place.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#clouds) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
