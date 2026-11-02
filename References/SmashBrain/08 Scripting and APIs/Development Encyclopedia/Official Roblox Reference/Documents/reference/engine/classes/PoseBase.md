---
title: PoseBase — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/PoseBase.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PoseBase.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PoseBase

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PoseBase.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Base class of all 'Pose Instance' objects.


Base class of all 'Pose Instance' objects.


**Inherits:** [Instance](Instance.md)

**Descendants:** [NumberPose](NumberPose.md), [Pose](Pose.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Instances

## Properties

### PoseBase.EasingDirection

The easing direction to use to reach the next Pose's value.


The easing direction to use to reach the next Pose's value.


**Type:** PoseEasingDirection

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### PoseBase.EasingStyle

The easing style to use to reach the next Pose's value.


The easing style to use to reach the next Pose's value.


**Type:** PoseEasingStyle

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### PoseBase.Weight

**Type:** float

**Deprecation Message:** This property is deprecated. Use the `Class.AnimationTrack:AdjustWeight()`
function when blending multiple animations.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
