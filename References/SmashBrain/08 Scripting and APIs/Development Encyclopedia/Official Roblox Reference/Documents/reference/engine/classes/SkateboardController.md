---
title: SkateboardController — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/SkateboardController.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SkateboardController.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SkateboardController

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SkateboardController.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Translates player input into throttle and steer axis values for a
[SkateboardPlatform](SkateboardPlatform.md).


A SkateboardController is an object responsible for translating PlayerActions
to movements with a [SkateboardPlatform](SkateboardPlatform.md).


**Inherits:** [Controller](Controller.md)

**Memory Category:** Instances

## Properties

### SkateboardController.Steer

The direction of movement, tied to the keys A and D. Must be 1 (right), 0
(straight), or -1 (left). Will refresh back to 0 unless constantly set.


The direction of movement, tied to the keys A and D. Must be 1 (right), 0
(straight), or -1 (left). Will refresh back to 0 unless constantly set.


**Type:** float

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Axes

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Basic"]

### SkateboardController.Throttle

The direction of movement, tied to the keys W and S. Must be an integer 1
(forward), 0 (null), or -1 (reverse). Will refresh back to 0 unless
constantly set.


The direction of movement, tied to the keys W and S. Must be an integer 1
(forward), 0 (null), or -1 (reverse). Will refresh back to 0 unless
constantly set.


**Type:** float

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Axes

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Basic"]

## Events

### SkateboardController.AxisChanged

Fired when any input state of the skateboard controller is updated.


Fired when any input state of the skateboard controller is updated. The
`axis` is fired with either `"Throttle"` if the throttle state of the
skateboard was updated or `"Steer"` if the steering state of the
skateboard was updated.


**Parameters**

- axis (`string`): A string, either `"Throttle"` or `"Steer"`, indicating which input
state of the skateboard controller changed.


**Security:** None

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#skateboardcontroller) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
