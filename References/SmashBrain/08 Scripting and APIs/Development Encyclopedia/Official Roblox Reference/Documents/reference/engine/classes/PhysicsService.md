---
title: PhysicsService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/PhysicsService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PhysicsService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PhysicsService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PhysicsService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Service that provides methods for creating and managing collision groups,
which control whether sets of [BaseParts](BasePart.md) collide with each
other.


[PhysicsService](PhysicsService.md) primarily contains methods for working with **collision
groups** which define whether a set of parts may or may not collide with parts
in other collision groups. You can register a collision group through
[RegisterCollisionGroup()](PhysicsService.md) and
assign parts to it by setting those parts'
[CollisionGroup](BasePart.md) property to the **name** of the
collision group.

Creating, deleting, and modifying collision relationships between collision
groups is limited to server-side [Scripts](Script.md).

See
[Collision Filtering](../../../workspace/collisions.md#collision-filtering)
for usage details in Studio and within scripts.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service"]

**Deprecation Message:** This service has been deprecated in favor of per-world collision group
configuration through `Class.WorldRoot` which should be used for collision
group management. Existing `Class.PhysicsService` calls will forward to
`Class.Workspace`.


**Memory Category:** Instances

## Methods

### PhysicsService:CollisionGroupContainsPart

Returns whether the part is in the collision group.


Returns whether the specified part is in the specified collision group.
This method will throw a runtime error in the following circumstances:

- The specified group does not exist.
- The specified part is not a [BasePart](BasePart.md).


**Parameters**

- name (`string`): The name of the collision group to check.


- part (`BasePart`): The `BasePart` to check for membership in the collision group.


**Returns**

- result (`boolean`): `true` if the part belongs to the specified collision group, `false`
otherwise.


**Tags:** ["Deprecated"]

**Deprecation Message:** This method has been deprecated. It's recommended that you query a part's
collision group through its `Class.BasePart.CollisionGroup|CollisionGroup`
property.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

### PhysicsService:CollisionGroupsAreCollidable

Returns whether the two groups will collide.


Returns whether the two specified collision groups will collide. This
method will also return true if either of the groups are unregistered, as
the default collision mask collides with all groups.


**Parameters**

- name1 (`string`): The name of the first collision group.


- name2 (`string`): The name of the second collision group.


**Returns**

- result (`boolean`): `true` if the two groups are set to collide, `false` otherwise. Also
returns `true` if either group is unregistered.


**Deprecation Message:** This method has been superseded by
`Class.WorldRoot:CollisionGroupsAreCollidable()` which should be used for
all new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### PhysicsService:CollisionGroupSetCollidable

Sets the collision status between two groups.


Sets the collision status between two groups. This method will throw an
error if either of the groups is unregistered, so it's recommended that
you confirm each group's registration through
[PhysicsService:IsCollisionGroupRegistered()](PhysicsService.md) before making this
call.


**Parameters**

- name1 (`string`): The name of the first collision group.


- name2 (`string`): The name of the second collision group.


- collidable (`boolean`): Whether the two groups should collide with each other.


**Returns**

- result (`()`): 

**Deprecation Message:** This method has been superseded by
`Class.WorldRoot:CollisionGroupSetCollidable()` which should be used for
all new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### PhysicsService:CreateCollisionGroup

Creates a new collision group with the given name, and returns the ID of
the created group.


Creates a new collision group with the given name, and returns the ID of
the created group.


**Parameters**

- name (`string`): The name of the new collision group to create.


**Returns**

- result (`int`): The integer ID assigned to the newly created collision group.


**Tags:** ["Deprecated"]

**Deprecation Message:** This method has been superseded by
`Class.WorldRoot:RegisterCollisionGroup()|RegisterCollisionGroup()` which
should be used for all new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

### PhysicsService:GetCollisionGroupId

Returns the ID of the collision group with the specified name.


This method returns the ID of the collision group with the specified name.
It will throw an error if no group with the given name exists.


**Parameters**

- name (`string`): The name of the collision group being retrieved.


**Returns**

- result (`int`): The ID of the retrieved collision group, or `nil` if no such group
exists.


**Tags:** ["Deprecated"]

**Deprecation Message:** This method has been deprecated. It's recommended that you query collision
groups by **name** through a part's
`Class.BasePart.CollisionGroup|CollisionGroup` property.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

### PhysicsService:GetCollisionGroupName

Returns the name of the group with the corresponding ID.


Returns the name of the collision group with the corresponding ID, or an
empty string if that ID (`0`–`31`) has not been assigned to a group. The
method throws an error if the ID is outside the valid range.


**Parameters**

- name (`int`): The integer ID of the collision group to look up.


**Returns**

- result (`string`): The name of the collision group with the given ID, or an empty string
if the ID has not been assigned to a group.


**Tags:** ["Deprecated"]

**Deprecation Message:** This method has been deprecated. It's recommended that you query collision
groups by **name** through a part's
`Class.BasePart.CollisionGroup|CollisionGroup` property.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

### PhysicsService:GetCollisionGroups

Returns a table with info on all of the place's collision groups.


Returns a table with info on all of the place's collision groups. Each
value in the returned table is itself a table containing three members:

<table>
  <thead>
    <tr>
      <th>Member</th>
      <th>Type</th>
      <th>Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>id</td>
      <td>integer</td>
      <td>The ID of the group.</td>
    </tr>
    <tr>
      <td>mask</td>
      <td>integer</td>
      <td>The collision group's mask; only for internal use.</td>
    </tr>
    <tr>
      <td>name</td>
      <td>string</td>
      <td>The name of the collision group.</td>
    </tr>
  </tbody>
</table>


**Returns**

- result (`Array`): An array of tables, each containing `name` (string), `id` (integer),
and `mask` (integer) fields for a registered collision group.


**Tags:** ["Deprecated"]

**Deprecation Message:** This method has been superseded by
`Class.WorldRoot:GetRegisteredCollisionGroups()|GetRegisteredCollisionGroups()`
which should be used for all new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

### PhysicsService:GetMaxCollisionGroups

Returns the maximum number of collision groups.


Returns the maximum number of collision groups the engine supports. This
value is currently 32.


**Returns**

- result (`int`): The maximum number of collision groups supported, currently 32.


**Deprecation Message:** This method has been superseded by
`Class.WorldRoot:GetMaxCollisionGroups()` which should be used for all new
work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### PhysicsService:GetRegisteredCollisionGroups

Returns a table with info on all of the place's collision groups.


Returns a table with info on all of the place's collision groups. Each
value in the returned table is itself a table and containing two members:

<table>
  <thead>
    <tr>
      <th>Member</th>
      <th>Type</th>
      <th>Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>mask</td>
      <td>integer</td>
      <td>The collision group's mask; only for internal use.</td>
    </tr>
    <tr>
      <td>name</td>
      <td>string</td>
      <td>Name of the collision group.</td>
    </tr>
  </tbody>
</table>


**Returns**

- result (`Array`): An array of tables, each containing `name` (string) and `mask`
(integer) fields for a registered collision group.


**Deprecation Message:** This method has been superseded by
`Class.WorldRoot:GetRegisteredCollisionGroups()` which should be used for
all new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### PhysicsService:IsCollisionGroupRegistered

Checks if a collision group is registered.


Checks if a collision group is registered. It's recommended that you call
this method before calling methods that throw errors for unregistered
collision groups, such as
[PhysicsService:CollisionGroupSetCollidable()](PhysicsService.md).


**Parameters**

- name (`string`): The name of the collision group to check.


**Returns**

- result (`boolean`): `true` if a collision group with the given name is registered, `false`
otherwise.


**Deprecation Message:** This method has been superseded by
`Class.WorldRoot:IsCollisionGroupRegistered()` which should be used for
all new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### PhysicsService:RegisterCollisionGroup

Registers a new collision group with the given name.


Registers a new collision group with the given name. The name cannot be
`"Default"`.

Note that this method has a slight performance overhead based on the
number of [BaseParts](BasePart.md) in the workspace, so it's recommended
that you register all collision groups at edit time through the Studio
[editor](../../../workspace/collisions.md#collision-groups) and call
[UnregisterCollisionGroup()](PhysicsService.md)
and [RenameCollisionGroup()](PhysicsService.md)
as infrequently as possible.


**Code Samples:** ["PhysicsService-RegisterCollisionGroup"]

**Parameters**

- name (`string`): The name of the collision group to register.


**Returns**

- result (`()`): 

**Deprecation Message:** This method has been superseded by
`Class.WorldRoot:RegisterCollisionGroup()` which should be used for all
new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### PhysicsService:RemoveCollisionGroup

Removes the collision group with the given name.


Removes the collision group with the given name. If an invalid name is
provided, this method will not do anything, although if the reserved name
`"Default"` is provided, it will throw an error. If there are any parts in
the collision group when it is removed, these parts will still maintain
the same collision group ID. The physical behavior of parts in a removed
group is undefined, so it is recommended to move any parts in a removed
group to another group. This method will throw a runtime error in the
following circumstances:

- The name `"Default"` is provided.
- The method is called from a client.


**Parameters**

- name (`string`): The name of the collision group to remove.


**Returns**

- result (`()`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This method has been superseded by
`Class.WorldRoot:UnregisterCollisionGroup()|UnregisterCollisionGroup()`
which should be used for all new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

### PhysicsService:RenameCollisionGroup

Renames specified collision group.


Renames the specified registered collision group, but does **not** rename
the [CollisionGroup](BasePart.md) property of parts that
utilize the group. The first argument of this method is the name of the
group to rename, the second argument is the new name for the group. If the
specified group does not exist, this method will not do anything. The
naming conventions for the new name follow the same rules as if the group
was being created with
[RegisterCollisionGroup()](PhysicsService.md).

This method will throw a runtime error in the following circumstances:

- Invalid or empty name provided for either argument.
- The method is called from a client.

Note that this method has a slight performance overhead based on the
number of [BaseParts](BasePart.md) in the workspace, so it's recommended
that you register all collision groups at edit time through the Studio
[editor](../../../workspace/collisions.md#collision-groups) and rename
them as infrequently as possible.


**Parameters**

- from (`string`): The current name of the collision group to rename.


- to (`string`): The new name for the collision group.


**Returns**

- result (`()`): 

**Deprecation Message:** This method has been superseded by
`Class.WorldRoot:RenameCollisionGroup()` which should be used for all new
work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### PhysicsService:SetPartCollisionGroup

Sets the collision group of a part.


This method sets the collision group of the specified part to the group
with the specified name. It is equivalent to setting the
[BasePart.CollisionGroupId](BasePart.md), although calling this method is the
recommended approach.

This method will throw a runtime error in the following circumstances:

- The part parameter is not a [BasePart](BasePart.md) instance.
- The specified group does not exist.


**Parameters**

- part (`BasePart`): The part being set.


- name (`string`): The name of collision group that the part's collision group is being
set to.


**Returns**

- result (`()`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This method has been deprecated. It's recommended that you set a part's
collision group by **name** through its
`Class.BasePart.CollisionGroup|CollisionGroup` property.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

### PhysicsService:UnregisterCollisionGroup

Unregisters the collision group for the given name.


Unregisters the collision group for the given name, with the following
behaviors:

- If an invalid name is provided, the method will not do anything.
- If the reserved name `"Default"` is provided **or** if the method is
  called from a client, it will throw an error.
- If there are any parts in the collision group when it is removed, those
  parts will still maintain the same collision group name. The physical
  behavior of parts in a removed group is undefined, so it's recommended
  to move any parts in a removed group to another group, such as the
  `"Default"` group.

Note that this method has a slight performance overhead based on the
number of [BaseParts](BasePart.md) in the workspace, so it's recommended
that you register all collision groups at edit time through the Studio
[editor](../../../workspace/collisions.md#collision-groups) and call this
method as infrequently as possible.


**Parameters**

- name (`string`): The name of the collision group to unregister.


**Returns**

- result (`()`): 

**Deprecation Message:** This method has been superseded by
`Class.WorldRoot:UnregisterCollisionGroup()` which should be used for all
new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

**Simulationaccess:** true

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#physicsservice) — 14 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
