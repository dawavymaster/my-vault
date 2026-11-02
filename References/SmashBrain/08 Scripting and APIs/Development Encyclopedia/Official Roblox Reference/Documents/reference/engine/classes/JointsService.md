---
title: JointsService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/JointsService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/JointsService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# JointsService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/JointsService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A service that stores joints created by surface connections.


The JointsService is a service that stores joints created by surface
connections. It also has API available for visualizing surface to surface
contact, and joining surfaces together.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "Deprecated"]

**Deprecation Message:** This service has been deprecated in favor of
[constraints](../../../physics/mechanical-constraints.md) which should be used
for surface connections instead


**Memory Category:** Instances

## Methods

### JointsService:ClearJoinAfterMoveJoints

Will remove any 'create joints' that were made visible via the
[JointsService:ShowPermissibleJoints()](JointsService.md) method.


Will remove any 'create joints' that were made visible via the
[JointsService:ShowPermissibleJoints()](JointsService.md) method.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

### JointsService:CreateJoinAfterMoveJoints

Updates all visible joints for the parts assigned by the
[JointsService:SetJoinAfterMoveTarget()](JointsService.md) and
[JointsService:SetJoinAfterMoveInstance()](JointsService.md) methods.


Updates all visible joints for the parts assigned by the
[JointsService:SetJoinAfterMoveTarget()](JointsService.md) and
[JointsService:SetJoinAfterMoveInstance()](JointsService.md) methods.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

### JointsService:SetJoinAfterMoveInstance

Sets the PVInstance that will be connected with the target PVInstance
specified by [JointsService:SetJoinAfterMoveTarget()](JointsService.md).


Sets the PVInstance that will be connected with the target PVInstance
specified by [JointsService:SetJoinAfterMoveTarget()](JointsService.md).


**Parameters**

- joinInstance (`Instance`): The [PVInstance](PVInstance.md) to be joined to the target set by
[JointsService:SetJoinAfterMoveTarget()](JointsService.md).


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

### JointsService:SetJoinAfterMoveTarget

Sets the PVInstance that will be connected with the PVInstance specified
by [JointsService:SetJoinAfterMoveInstance()](JointsService.md).


Sets the PVInstance that will be connected with the PVInstance specified
by [JointsService:SetJoinAfterMoveInstance()](JointsService.md).


**Parameters**

- joinTarget (`Instance`): The [PVInstance](PVInstance.md) to serve as the connection target for the
instance set by [JointsService:SetJoinAfterMoveInstance()](JointsService.md).


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

### JointsService:ShowPermissibleJoints

When used it will visibly display a potential surface connection between
the two [BasePart](BasePart.md), which were set with
[JointsService:SetJoinAfterMoveTarget()](JointsService.md) and
[JointsService:SetJoinAfterMoveInstance()](JointsService.md).


When used it will visibly display a potential surface connection between
the two [BasePart](BasePart.md), which were set with
[JointsService:SetJoinAfterMoveTarget()](JointsService.md) and
[JointsService:SetJoinAfterMoveInstance()](JointsService.md).


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20J-M.md#jointsservice) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
