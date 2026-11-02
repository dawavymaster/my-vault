---
title: WorldRoot — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/WorldRoot.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/WorldRoot.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# WorldRoot

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/WorldRoot.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Base class for handling physics simulation and 3D spatial queries.


This base class provides an API for any instance intended for handling 3D
spatial queries and simulation, such as [Workspace](Workspace.md) and
[WorldModel](WorldModel.md).


**Inherits:** [Model](Model.md)

**Descendants:** [Workspace](Workspace.md), [WorldModel](WorldModel.md)

**Tags:** ["NotCreatable"]

**Memory Category:** BaseParts

## Methods

### WorldRoot:ArePartsTouchingOthers

Returns true if any of the given [BasePart](BasePart.md) are touching any other
parts.


**ArePartsTouchingOthers** returns true if at least one of the given
[BasePart](BasePart.md) are touching any other parts. Two parts are considered
"touching" if they are within the distance threshold, `overlapIgnored`.

If no parts are provided, false is returned.


**Code Samples:** ["checking-for-touching-parts"]

**Parameters**

- partList (`Instances`): A list of parts checks to see if any parts in the list are touching
any parts not in the list.


- overlapIgnored (`float`): The part overlap threshold in studs that is ignored before parts are
considered to be touching.


**Returns**

- result (`boolean`): True if and only if any of the [parts](Part.md) in `partList` are
touching any other parts (parts not in the partList). False if no
parts are passed.


**Security:** None

**Thread Safety:** Unsafe

**Simulationaccess:** true

### WorldRoot:Blockcast

Casts a block shape in a given direction and returns a
[RaycastResult](../datatypes/RaycastResult.md) if the shape hits a [BasePart](BasePart.md) or
[Terrain](Terrain.md) cell.


Casts a block shape in a given direction and returns the first collision
with a [BasePart](BasePart.md) or [Terrain](Terrain.md) cell. This is analogous to how
[WorldRoot:Raycast()](WorldRoot.md) casts a linear ray in a direction to find a
collision, but it uses a 3D shape instead of a ray.

Unlike [WorldRoot:GetPartsInPart()](WorldRoot.md), this method does not detect
[BaseParts](BasePart.md) that **initially** intersect the shape.

If a hit is detected, a [RaycastResult](../datatypes/RaycastResult.md) is returned containing
the hit information. The [Distance](../datatypes/RaycastResult.md)
property represents the distance the shape has to travel to find a hit,
and the [Position](../datatypes/RaycastResult.md) property represents the
intersection point that causes the hit.

This method throws an error if it is passed invalid [CFrame](../datatypes/CFrame.md),
size, or direction inputs.


**Code Samples:** ["worldroot---blockcast"]

**Parameters**

- cframe (`CFrame`): The initial position and rotation of the cast block shape.


- size (`Vector3`): The size of the cast block shape in studs. The maximum size is 512
studs.


- direction (`Vector3`): Direction of the shapecast, with the magnitude representing the
maximum distance the shape can travel. The maximum distance is 1024
studs.


- params (`RaycastParams`): An object used to specify hit eligibility in the shapecast operation.
If not provided, default values are used where all parts are
considered and [Terrain](Terrain.md) water is not ignored.


**Returns**

- result (`RaycastResult?`): Contains the result of the shapecast operation, or `nil` if no
eligible [BasePart](BasePart.md) or [Terrain](Terrain.md) cell was hit.


**Security:** None

**Thread Safety:** Safe

**Simulationaccess:** true

### WorldRoot:BulkMoveTo

Moves an array of [BaseParts](BasePart.md) to an array of
[CFrames](../datatypes/CFrame.md).


This function moves an array of [BaseParts](BasePart.md) to an array of
[CFrames](../datatypes/CFrame.md) without necessarily firing the default property
[Changed](Object.md) events. This provides a very fast way to
move large numbers of parts, as you don't have to pay the cost of separate
property sets for each individual part.

Both `partList` and `cframeList` are sequential arrays (Luau tables with
integer indices starting at 1), not dictionaries. Each part at index `i`
in `partList` is moved to the [CFrame](../datatypes/CFrame.md) at index `i` in
`cframeList`. The arrays must contain the same number of entries.

```lua
local Workspace = game:GetService("Workspace")

local partList = { Workspace.Part1, Workspace.Part2 }
local cframeList = { CFrame.new(0, 5, 0), CFrame.new(10, 5, 0) }
Workspace:BulkMoveTo(partList, cframeList, Enum.BulkMoveMode.FireCFrameChanged)
```

The third argument allows you to further optimize the movement operation.
By default, the [Changed](Object.md) event of each part fires
for [Position](BasePart.md),
[Orientation](BasePart.md), and
[CFrame](BasePart.md). However, if you specify
[FireCFrameChanged](../enums/BulkMoveMode.md) as the third argument, only the
[Changed](Object.md) event for the
[CFrame](BasePart.md) property will fire.

Note that you should only use this function if you're sure that part
movement is a bottleneck in your code. Simply setting the
[CFrame](BasePart.md) property of individual parts and welded
models is fast enough in the majority of cases.


**Parameters**

- partList (`Instances`): An array of [BaseParts](BasePart.md) to be moved. Each entry is
matched by index to the corresponding entry in `cframeList`.


- cframeList (`Array`): An array of [CFrames](../datatypes/CFrame.md) that the parts will be moved to,
matched by index to `partList`. Both arrays must be the same length.


- eventMode (`BulkMoveMode`): An [BulkMoveMode](../enums/BulkMoveMode.md) enum specifying which
[Changed](Object.md) events fire during the move. Default is
[FireAllEvents](../enums/BulkMoveMode.md).


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Simulationaccess:** true

### WorldRoot:CollisionGroupsAreCollidable

Returns whether the two groups will collide in this world.


Returns whether the two specified collision groups will collide in this
world. This method will also return `true` if either of the groups are
unregistered in this world, as the default collision mask collides with
all groups.


**Parameters**

- name1 (`string`): 

- name2 (`string`): 

**Returns**

- result (`boolean`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### WorldRoot:CollisionGroupSetCollidable

Sets the collision status between two groups in this world.


Sets the collision status between two groups in this world. This method
will throw an error if either of the groups is unregistered in this world,
so it's recommended that you confirm each group's registration through
[WorldRoot:IsCollisionGroupRegistered()](WorldRoot.md) before making this call.


**Parameters**

- name1 (`string`): 

- name2 (`string`): 

- collidable (`boolean`): 

**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### WorldRoot:FindPartOnRay

Returns the first [BasePart](BasePart.md) or [Terrain](Terrain.md) cell intersecting
with the given [Ray](../datatypes/Ray.md).


**FindPartOnRay** uses [raycasting](../../../workspace/raycasting.md) to
find the first [BasePart](BasePart.md) or [Terrain](Terrain.md) cell intersecting with
a given [Ray](../datatypes/Ray.md). This function returns the [BasePart](BasePart.md) or
terrain cell hit, the point of intersection, the surface normal at the
point of intersection, and the associated [Material](../enums/Material.md) hit.

If the `ignoreDescendantsInstance` parameter is provided, the raycasting
calculation will ignore the given object and all of its descendants. It
behaves similar to the [Mouse.TargetFilter](Mouse.md) property.

The `terrainCellsAreCubes` and `ignoreWater` parameters determine whether
[Terrain](Terrain.md) cells should be treated as cubes or not, and whether water
should be ignored or not.

In order to include or exclude multiple objects and their descendants, use
the [WorldRoot:FindPartOnRayWithWhitelist()](WorldRoot.md) and
[WorldRoot:FindPartOnRayWithIgnoreList()](WorldRoot.md) variants.

#### Notes

- Theoretically, a ray extends infinitely in one direction. However, the
  max length of the direction vector on Roblox is 15000 studs.
- The length (magnitude) of the directional vector is important, as parts
  further away than its length will not be tested.
- If the ray does not intersect anything, the return values will be `nil`
  and the point at the end of the ray, respectively.
- Parts that are in a
  [collision group](../../../workspace/collisions.md#collision-filtering)
  that does not collide with the "Default" collision group are ignored
  implicitly.


**Parameters**

- ray (`Ray`): A [Ray](../datatypes/Ray.md) whose origin and direction define the raycast.


- ignoreDescendantsInstance (`Instance`): An [Instance](Instance.md) whose descendants are ignored in the raycast.


- terrainCellsAreCubes (`boolean`): Whether [Terrain](Terrain.md) cells are treated as full cubes when
calculating intersection. Default is false.


- ignoreWater (`boolean`): Whether [Terrain](Terrain.md) water cells are ignored by the ray. Default is
false.


**Returns**

- result (`Tuple`): The [BasePart](BasePart.md) or [Terrain](Terrain.md) cell hit, the
[Vector3](../datatypes/Vector3.md) point of intersection, the [Vector3](../datatypes/Vector3.md)
surface normal at the point of intersection, and the [Material](../enums/Material.md)
of the [BasePart](BasePart.md) or terrain cell hit.


**Tags:** ["Deprecated"]

**Deprecation Message:** This function has been deprecated. Use `Class.WorldRoot:Raycast()` along
with `Datatype.RaycastParams` for new work.


**Security:** None

**Thread Safety:** Unsafe

### WorldRoot:findPartOnRay

**Parameters**

- ray (`Ray`): 

- ignoreDescendantsInstance (`Instance`): 

- terrainCellsAreCubes (`boolean`): 

- ignoreWater (`boolean`): 

**Returns**

- result (`Tuple`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This deprecated function is a variant of `Class.WorldRoot:FindPartOnRay()`
which should be used instead.


**Security:** None

**Thread Safety:** Unsafe

### WorldRoot:FindPartOnRayWithIgnoreList

Returns the first [BasePart](BasePart.md) or [Terrain](Terrain.md) cell intersecting
with the given [Ray](../datatypes/Ray.md) that isn't in, nor is a descendant of an
object in, the given ignore list.


This function is a variant of [WorldRoot:FindPartOnRay()](WorldRoot.md) with the
addition of an ignore list. This lets you ignore certain parts or
[Models](Model.md).

Those looking to **include** a specific group of objects should instead
use [WorldRoot:FindPartOnRayWithWhitelist()](WorldRoot.md).


**Parameters**

- ray (`Ray`): A [Ray](../datatypes/Ray.md) whose origin and direction define the raycast.


- ignoreDescendantsTable (`Instances`): An array of objects whose descendants are excluded from the raycast.


- terrainCellsAreCubes (`boolean`): Whether [Terrain](Terrain.md) cells are treated as full cubes when
calculating intersection. Default is false.


- ignoreWater (`boolean`): Whether [Terrain](Terrain.md) water cells are ignored by the ray. Default is
false.


**Returns**

- result (`Tuple`): The [BasePart](BasePart.md) or [Terrain](Terrain.md) cell hit, the
[Vector3](../datatypes/Vector3.md) point of intersection, the [Vector3](../datatypes/Vector3.md)
surface normal at the point of intersection, and the [Material](../enums/Material.md)
of the [BasePart](BasePart.md) or terrain cell hit.


**Tags:** ["Deprecated"]

**Deprecation Message:** This function has been deprecated. Use `Class.WorldRoot:Raycast()` along
with `Datatype.RaycastParams` for new work.


**Security:** None

**Thread Safety:** Unsafe

### WorldRoot:FindPartOnRayWithWhitelist

Returns the first [BasePart](BasePart.md) or [Terrain](Terrain.md) cell intersecting
with the given [Ray](../datatypes/Ray.md) that is in, or is a descendant of an object
in, the given inclusion list.


This function is a variant of [WorldRoot:FindPartOnRay()](WorldRoot.md) with the
addition of an inclusion list. This lets you detect only certain parts or
[Models](Model.md) and is particularly useful when, for example, looking
for points of intersection between a ray and a single part.

If a `nil` value is given in the inclusion list, instances after it will
be disregarded.

Those looking to **exclude** a specific group of objects should instead
use [WorldRoot:FindPartOnRayWithIgnoreList()](WorldRoot.md).


**Parameters**

- ray (`Ray`): A [Ray](../datatypes/Ray.md) whose origin and direction define the raycast.


- whitelistDescendantsTable (`Instances`): An array of objects whose descendants are the only candidates
considered in the raycast.


- ignoreWater (`boolean`): Whether [Terrain](Terrain.md) water cells are ignored by the ray. Default is
false.


**Returns**

- result (`Tuple`): The [BasePart](BasePart.md) or [Terrain](Terrain.md) cell hit, the
[Vector3](../datatypes/Vector3.md) point of intersection, the [Vector3](../datatypes/Vector3.md)
surface normal at the point of intersection, and the [Material](../enums/Material.md)
of the [BasePart](BasePart.md) or terrain cell hit.


**Tags:** ["Deprecated"]

**Deprecation Message:** This function has been deprecated. Use `Class.WorldRoot:Raycast()` along
with `Datatype.RaycastParams` for new work.


**Security:** None

**Thread Safety:** Unsafe

### WorldRoot:FindPartsInRegion3

Returns an array of [BaseParts](BasePart.md) in the given
[Region3](../datatypes/Region3.md).


Returns an array of [BaseParts](BasePart.md) in the given
[Region3](../datatypes/Region3.md).

This function takes an optional maxParts parameter (default 20) which
limits the number of [BaseParts](BasePart.md) that can be returned. Once
this number has been reached, the search for [BaseParts](BasePart.md)
will stop. This means some [BaseParts](BasePart.md) may not be returned
even if they are within the [Region3](../datatypes/Region3.md)

The optional `ignoreDescendantsInstance` parameter can be used to specify
a specific instance for whom itself and all of its descendants should be
ignored by this function. This can be useful when, for example, looking to
see if any [BaseParts](BasePart.md) are inside a [BasePart](BasePart.md) other
than the [BasePart](BasePart.md) itself.

```
local min = part.Position - (0.5 * part.Size)
local max = part.Position + (0.5 * part.Size)
local region = Region3.new(min, max)
local parts = worldroot:FindPartsInRegion3(region, part)  -- Ignore part
```

The [WorldRoot:FindPartsInRegion3WithIgnoreList()](WorldRoot.md) and
[WorldRoot:FindPartsInRegion3WithWhiteList()](WorldRoot.md) variants of this
method exist to provide specific exclusion and inclusion functionality.

If no [BaseParts](BasePart.md) are found, an empty array will be
returned.


**Parameters**

- region (`Region3`): The [Region3](../datatypes/Region3.md) to be checked.


- ignoreDescendantsInstance (`Instance`): An [Instance](Instance.md) to be ignored.


- maxParts (`int`): The maximum amount of [BaseParts](BasePart.md) to be returned.


**Returns**

- result (`List<BasePart>`): An array of [BaseParts](BasePart.md) within the [Region3](../datatypes/Region3.md).


**Tags:** ["Deprecated"]

**Deprecation Message:** This function has been deprecated. Use
`Class.WorldRoot:GetPartBoundsInBox()` along with `Datatype.OverlapParams`
for new work.


**Security:** None

**Thread Safety:** Unsafe

### WorldRoot:findPartsInRegion3

**Parameters**

- region (`Region3`): 

- ignoreDescendantsInstance (`Instance`): 

- maxParts (`int`): 

**Returns**

- result (`List<BasePart>`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This deprecated function is a variant of
`Class.WorldRoot:FindPartsInRegion3()` which should be used instead.


**Security:** None

**Thread Safety:** Unsafe

### WorldRoot:FindPartsInRegion3WithIgnoreList

Returns an array of [BaseParts](BasePart.md) in the given
[Region3](../datatypes/Region3.md) that aren't in, or a descendant of an entry in, the
given ignore list.


Returns an array of [BaseParts](BasePart.md) in the given
[Region3](../datatypes/Region3.md) that aren't in, or a descendant of an entry in, the
given ignore list.

If a `nil` value is given in the ignore list, instances after this value
will not be ignored. If no [BaseParts](BasePart.md) are found, an empty
array will be returned.

This function is a variant of [WorldRoot:FindPartsInRegion3()](WorldRoot.md) with
the addition of an ignore list. This allows the developer to exclude
certain [BaseParts](BasePart.md) or [Models](Model.md) from the
search. Those looking to find [BaseParts](BasePart.md) in a
[Region3](../datatypes/Region3.md) using an inclusion list should use
[WorldRoot:FindPartsInRegion3WithWhiteList()](WorldRoot.md).


**Parameters**

- region (`Region3`): The [Region3](../datatypes/Region3.md) to be checked.


- ignoreDescendantsTable (`Instances`): An array of objects to be ignored.


- maxParts (`int`): The maximum number of [BaseParts](BasePart.md) to be returned.


**Returns**

- result (`List<BasePart>`): An array of [BaseParts](BasePart.md) found within the
[Region3](../datatypes/Region3.md).


**Tags:** ["Deprecated"]

**Deprecation Message:** This function has been deprecated. Use
`Class.WorldRoot:GetPartBoundsInBox()` along with `Datatype.OverlapParams`
for new work.


**Security:** None

**Thread Safety:** Unsafe

### WorldRoot:FindPartsInRegion3WithWhiteList

Returns an array of [BaseParts](BasePart.md) in the given
[Region3](../datatypes/Region3.md) that are in, or descendant of an entry in, the given
inclusion list.


Returns an array of [BaseParts](BasePart.md) in the given
[Region3](../datatypes/Region3.md) that are in, or descendant of an entry in, the given
inclusion list.

If a `nil` value is given in the inclusion list, instances after this
value will not be ignored. If no [BaseParts](BasePart.md) are found, an
empty array will be returned.

This function is a variant of [WorldRoot:FindPartsInRegion3()](WorldRoot.md) with
the addition of an inclusion list. This allows the developer to include
only certain [BaseParts](BasePart.md) or [Models](Model.md) in the
search. Those looking to find [BaseParts](BasePart.md) in a
[Region3](../datatypes/Region3.md) using an exclusion list should use
[WorldRoot:FindPartsInRegion3WithIgnoreList()](WorldRoot.md).


**Parameters**

- region (`Region3`): The [Region3](../datatypes/Region3.md) to be checked.


- whitelistDescendantsTable (`Instances`): An array of objects to check.


- maxParts (`int`): The maximum number of [BaseParts](BasePart.md) to be returned.


**Returns**

- result (`List<BasePart>`): An array of [BaseParts](BasePart.md) within the [Region3](../datatypes/Region3.md).


**Tags:** ["Deprecated"]

**Deprecation Message:** This function has been deprecated. Use
`Class.WorldRoot:GetPartBoundsInBox()` along with `Datatype.OverlapParams`
for new work.


**Security:** None

**Thread Safety:** Unsafe

### WorldRoot:GetMaxCollisionGroups

Returns the maximum number of collision groups in this world.


Returns the maximum number of collision groups the engine supports per
world. This value is currently 32.


**Returns**

- result (`int`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### WorldRoot:GetPartBoundsInBox

Returns an array of parts whose **bounding boxes** overlap a given box.


[WorldRoot:GetPartBoundsInBox()](WorldRoot.md) returns an array of parts whose
**bounding boxes** overlap a box whose volume is described using the given
center ([CFrame](https://create.roblox.com/docs/reference/engine/datatypes/CFrame.md%29) and size ([Vector3](https://create.roblox.com/docs/reference/engine/datatypes/Vector3.md%29).

As emphasized, this spatial query method efficiently considers the volume
of parts' bounding boxes rather than their actual occupied volume. This
may be important when considering cylinders, spheres, unions, and
[MeshParts](MeshPart.md) which have non-block shapes. For cases where
accuracy especially matters, use [WorldRoot:GetPartsInPart()](WorldRoot.md)
instead, or further filter the results of this method yourself.

This method uses a [OverlapParams](../datatypes/OverlapParams.md) object to describe reusable
portions of the spatial query, such as an inclusion or exclusion list, the
maximum number of parts to query, what
[collision group](../../../workspace/collisions.md#collision-filtering) to
use, and whether the query favors an intersected part's
[BasePart.CanCollide](BasePart.md) value over its [BasePart.CanQuery](BasePart.md)
value.


**Parameters**

- cframe (`CFrame`): The location of the center of the given box volume to be queried.


- size (`Vector3`): The size of the given box volume to be queried.


- overlapParams (`OverlapParams`): Contains reusable portions of the spatial query parameters.


**Returns**

- result (`List<BasePart>`): An array of [BaseParts](BasePart.md) which matched the spatial
query.


**Tags:** ["CustomLuaState"]

**Security:** None

**Thread Safety:** Safe

**Simulationaccess:** true

### WorldRoot:GetPartBoundsInRadius

Returns an array of parts whose **bounding boxes** overlap a given sphere.


[WorldRoot:GetPartBoundsInRadius()](WorldRoot.md) returns an array of parts whose
**bounding boxes** overlap a sphere whose volume is described using the
given center ([Vector3](https://create.roblox.com/docs/reference/engine/datatypes/Vector3.md%29) and radius (number).

As emphasized, this spatial query method efficiently considers the volume
of parts' bounding boxes rather than their actual occupied volume. This
may be important when considering cylinders, spheres, unions, and
[MeshParts](MeshPart.md) which have non-block shapes. For cases where
accuracy especially matters, use [WorldRoot:GetPartsInPart()](WorldRoot.md)
instead, or further filter the results of this method yourself.

This method uses a [OverlapParams](../datatypes/OverlapParams.md) object to describe reusable
portions of the spatial query, such as an inclusion or exclusion list, the
maximum number of parts to query, what
[collision group](../../../workspace/collisions.md#collision-filtering) to
use, and whether the query favors an intersected part's
[BasePart.CanCollide](BasePart.md) value over its [BasePart.CanQuery](BasePart.md)
value.


**Parameters**

- position (`Vector3`): The location of the center of the given sphere volume to be queried.


- radius (`float`): The radius of the given sphere volume to be queried.


- overlapParams (`OverlapParams`): Contains reusable portions of the spatial query parameters.


**Returns**

- result (`List<BasePart>`): An array of [BaseParts](BasePart.md) which matched the spatial
query.


**Tags:** ["CustomLuaState"]

**Security:** None

**Thread Safety:** Safe

**Simulationaccess:** true

### WorldRoot:GetPartsInPart

Returns an array of parts whose occupied space is shared with the given
part.


[WorldRoot:GetPartsInPart()](WorldRoot.md) returns an array of parts whose
occupied space is shared with the given part (which must exist in the same
[WorldRoot](WorldRoot.md) as the parts to be queried). This method can be used in
place of [BasePart:GetTouchingParts()](BasePart.md) and is generally a better
choice.

As noted, this spatial query method considers the **exact volume**
occupied by the given part using a full geometric collision check. As an
example, a concave/hollow part won't match queried parts within it unless
they actually overlap/touch such a part. For simpler volumes, consider
using [WorldRoot:GetPartBoundsInBox()](WorldRoot.md) or
[WorldRoot:GetPartBoundsInRadius()](WorldRoot.md), as they are less accurate but
perform more efficiently.

This method uses a [OverlapParams](../datatypes/OverlapParams.md) object to describe reusable
portions of the spatial query, such as an inclusion or exclusion list, the
maximum number of parts to query, what
[collision group](../../../workspace/collisions.md#collision-filtering) to
use, and whether the query favors an intersected part's
[BasePart.CanCollide](BasePart.md) value over its [BasePart.CanQuery](BasePart.md)
value.


**Parameters**

- part (`BasePart`): The part whose volume is to be checked against other parts.


- overlapParams (`OverlapParams`): Contains reusable portions of the spatial query parameters.


**Returns**

- result (`List<BasePart>`): An array of [BaseParts](BasePart.md) which matched the spatial
query.


**Tags:** ["CustomLuaState"]

**Security:** None

**Thread Safety:** Safe

**Simulationaccess:** true

### WorldRoot:GetRegisteredCollisionGroups

Returns a table with info on all of this world's collision groups.


Returns a table with info on all of this world's collision groups. Each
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

- result (`Array`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### WorldRoot:IKMoveTo

Moves the specified part to the specified location via inverse kinematics
rather than moving it there directly, to ensure any joints, constraints,
or collisions that part is participating in remain physically satisfied.


This function moves the specified part to the specified location via
[inverse kinematics](https://en.wikipedia.org/wiki/Inverse_kinematics)
rather than moving it there directly, to ensure any joints,
[constraints](Constraint.md), or collisions that part is participating
in remain physically satisfied. Currently this function is only available
in Studio to [plugins](Plugin.md), as it currently conflicts with the
physics of a running game.

**Translate stiffness** is a number between 0 and 1 specifying how
aggressively to match the part's position to the position part of the
target CFrame. **Rotate stiffness** is a number between 0 and 1 specifying
how aggressively to match the part's rotation to the rotation part of the
target CFrame.

For example:

- If translate stiffness and rotate stiffness are both equal to 1, then
  the part will be moved exactly to the target CFrame regardless of what
  physical constraints there are on it.
- If translate stiffness and rotate stiffness are both equal to 0.5, then
  the part will try to move to exactly the target CFrame, but may be
  pushed out of the way by physical constraints on it.
- If translate stiffness and rotate stiffness are both equal to 0, then
  the target CFrame will be ignored and physical constraints will be
  solved for the object at the position where it was.


**Parameters**

- part (`BasePart`): The part being moved.


- target (`CFrame`): The location to move the specified part.


- translateStiffness (`float`): A number between 0 and 1 specifying how aggressively to match the
part's position to the position part of the target [CFrame](../datatypes/CFrame.md).


- rotateStiffness (`float`): A number between 0 and 1 specifying how aggressively to match the
part's rotation to the rotation part of the target [CFrame](../datatypes/CFrame.md).


- collisionsMode (`IKCollisionsMode`): Allows you to specify what objects should be effected by the physical
resolution.


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

**Simulationaccess:** true

### WorldRoot:IsCollisionGroupRegistered

Checks if a collision group is registered in this world.


Checks if a collision group is registered in this world. It's recommended
that you call this method before calling methods that throw errors for
unregistered collision groups, such as
[WorldRoot:CollisionGroupSetCollidable()](WorldRoot.md).


**Parameters**

- name (`string`): 

**Returns**

- result (`boolean`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### WorldRoot:IsRegion3Empty

Returns a bool indicating whether there are no [BaseParts](BasePart.md)
within the given [Region3](../datatypes/Region3.md).


**IsRegion3Empty** returns a bool indicating whether there are no
[BaseParts](BasePart.md) within the given [Region3](../datatypes/Region3.md).

The optional `ignoreDescendantsInstance` parameter can be used to specify
a specific instance for whom itself and all of its descendants should be
ignored by this function. This can be useful when, for example, looking to
see if any [BaseParts](BasePart.md) are inside a [BasePart](BasePart.md) other
than the [BasePart](BasePart.md) itself.

```
local min = part.Position - (0.5 * part.Size)
local max = part.Position + (0.5 * part.Size)
local region = Region3.new(min, max)
local isPartEmpty = worldroot:IsRegion3Empty(region, part)  -- Ignore part
```

If more than one object and its descendants need to be excluded from the
search, developers should use
[WorldRoot:IsRegion3EmptyWithIgnoreList()](WorldRoot.md).

This function only returns if a region is empty or not. Developers looking
to find [BaseParts](BasePart.md) in a region should use
[WorldRoot:FindPartsInRegion3()](WorldRoot.md).

#### How do Region3 checks work?

Checking if a part overlaps a [Region3](../datatypes/Region3.md) is not a simple process.
It actually is time consuming and complicated. Instead it checks if parts
are roughly in the same area. When this function is called, it figures out
which voxels contain the [Region3](../datatypes/Region3.md). It then figures out which
parts might be in those voxels. It does this by comparing the axis-aligned
bounding box (sometimes called the AABB) of the part with the voxels. The
axis-aligned bounding box can be seen in Roblox Studio when a part is
selected.

This means that the area that is inspected by the function may be larger
than the [Region3](../datatypes/Region3.md). For this reason it is recommended to make
sure that the [Region3](../datatypes/Region3.md) is on the voxel grid. The best way to do
this is by setting the coordinates of the [Region3](../datatypes/Region3.md) to multiples
of 4 (since voxels are 4 x 4 x 4 studs).

This method is a fairly quick and easy way to see if any parts are in a
general area. If a game needs to know if parts are exactly in an area,
then [BasePart:GetTouchingParts()](BasePart.md) should be used. There is a higher
cost to using [BasePart:GetTouchingParts()](BasePart.md) since a part is needed
in the [WorldRoot](WorldRoot.md) and the function takes more time to run.


**Parameters**

- region (`Region3`): The [Region3](../datatypes/Region3.md) to be checked.


- ignoreDescendentsInstance (`Instance`): An [Instance](Instance.md) to be ignored.


**Returns**

- result (`boolean`): True if the [Region3](../datatypes/Region3.md) is empty.


**Tags:** ["Deprecated"]

**Deprecation Message:** This function has been deprecated. Use
`Class.WorldRoot:GetPartBoundsInBox()` along with `Datatype.OverlapParams`
for new work.


**Security:** None

**Thread Safety:** Unsafe

### WorldRoot:IsRegion3EmptyWithIgnoreList

Returns a boolean indicating whether there are no
[BaseParts](BasePart.md) within the given [Region3](../datatypes/Region3.md), ignoring
any [BaseParts](BasePart.md) that are descendants of the objects within
the given ignore list.


Returns a boolean indicating whether there are no
[BaseParts](BasePart.md) within the given [Region3](../datatypes/Region3.md), ignoring
any [BaseParts](BasePart.md) that are descendants of the objects within
the given ignore list. If a `nil` value is given in the ignore list,
instances after this value will not be ignored.

This function only returns if a region is empty or not. Developers looking
to find specific [BaseParts](BasePart.md) in a region should use
[WorldRoot:FindPartsInRegion3WithIgnoreList()](WorldRoot.md).

This function is a variant of [WorldRoot:IsRegion3Empty()](WorldRoot.md) with the
addition of an ignore list. In cases where an inclusion list is required
instead, developers should check to see if any parts are returned by
[WorldRoot:FindPartsinRegion3WithWhitelist()](WorldRoot.md).


**Parameters**

- region (`Region3`): The [Region3](../datatypes/Region3.md) to be checked.


- ignoreDescendentsTable (`Instances`): An array of objects to be ignored.


**Returns**

- result (`boolean`): True if the [Region3](../datatypes/Region3.md) is empty.


**Tags:** ["Deprecated"]

**Deprecation Message:** This function has been deprecated. Use
`Class.WorldRoot:GetPartBoundsInBox()` along with `Datatype.OverlapParams`
for new work.


**Security:** None

**Thread Safety:** Unsafe

### WorldRoot:Raycast

Casts a ray using an origin, direction, and optional
[RaycastParams](../datatypes/RaycastParams.md), then returns a [RaycastResult](../datatypes/RaycastResult.md) if an
eligible object or terrain intersects the ray.


Casts a ray using an origin, direction, and optional
[RaycastParams](../datatypes/RaycastParams.md). If it finds an eligible [BasePart](BasePart.md) or
[Terrain](Terrain.md) cell, a [RaycastResult](../datatypes/RaycastResult.md) is returned containing
the results of the operation. If no [RaycastParams](../datatypes/RaycastParams.md) object is
provided, the defaults are used (all parts are considered and
[Terrain](Terrain.md) water is not ignored).

Note that the length (magnitude) of the directional vector is important,
as objects/terrain further away than its length will not be tested. If
you're using a [CFrame](../datatypes/CFrame.md) to help create the ray components,
consider using [CFrame.LookVector](../datatypes/CFrame.md) as the directional vector and
multiply it by the desired length as shown in the example below. The
maximum length of the direction vector is 15,000 studs.

This method does **not** use a [Ray](../datatypes/Ray.md) object, but its origin and
direction components can be borrowed from [Ray.Origin](../datatypes/Ray.md) and
[Ray.Direction](../datatypes/Ray.md).


**Code Samples:** ["worldroot---raycast"]

**Parameters**

- origin (`Vector3`): The origin point of the ray.


- direction (`Vector3`): The directional vector of the ray. Note that the length of this vector
matters, as parts/terrain further away than its length will not be
tested.


- raycastParams (`RaycastParams`): An object used to specify hit eligibility in the raycast operation. If
not provided, default values are used where all parts are considered
and [Terrain](Terrain.md) water is not ignored.


**Returns**

- result (`RaycastResult?`): Contains the results of a raycast operation, or `nil` if no eligible
[BasePart](BasePart.md) or [Terrain](Terrain.md) cell was hit.


**Security:** None

**Thread Safety:** Safe

**Simulationaccess:** true

### WorldRoot:RegisterCollisionGroup

Registers a new collision group in this world with the given name.


Registers a new collision group in this world with the given name. The
name cannot be `"Default"`.

Note that this method has a slight performance overhead based on the
number of [BaseParts](BasePart.md) in the world, so it's recommended
that you register all collision groups at edit time through the Studio
[editor](../../../workspace/collisions.md#collision-groups) and call
[UnregisterCollisionGroup()](WorldRoot.md)
and [RenameCollisionGroup()](WorldRoot.md) as
infrequently as possible.


**Parameters**

- name (`string`): 

**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### WorldRoot:RenameCollisionGroup

Renames specified collision group in this world.


Renames the specified registered collision group in this world, but does
**not** rename the [CollisionGroup](BasePart.md) property
of parts that utilize the group. The first argument of this method is the
name of the group to rename, the second argument is the new name for the
group. If the specified group does not exist, this method will not do
anything. The naming conventions for the new name follow the same rules as
if the group was being created with
[RegisterCollisionGroup()](WorldRoot.md).

This method will throw a runtime error in the following circumstances:

- Invalid or empty name provided for either argument.
- The method is called from a client.

Note that this method has a slight performance overhead based on the
number of [BaseParts](BasePart.md) in the world, so it's recommended
that you register all collision groups at edit time through the Studio
[editor](../../../workspace/collisions.md#collision-groups) and rename
them as infrequently as possible.


**Parameters**

- from (`string`): 

- to (`string`): 

**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### WorldRoot:Shapecast

Casts the shape of a given [BasePart](BasePart.md) in a direction and returns a
[RaycastResult](../datatypes/RaycastResult.md) if the shape hits a [BasePart](BasePart.md) or
[Terrain](Terrain.md) cell.


Casts the shape of the given [BasePart](BasePart.md) in a given direction and
returns the first collision with a [BasePart](BasePart.md) or [Terrain](Terrain.md)
cell. This is analogous to how [WorldRoot:Raycast()](WorldRoot.md) casts a linear
ray in a direction to find a collision, but it uses a 3D shape instead of
a ray. Unlike [WorldRoot:Blockcast()](WorldRoot.md) and
[WorldRoot:Spherecast()](WorldRoot.md), which use a simple box or sphere, this
method casts the actual geometry of the provided part.

Unlike [WorldRoot:GetPartsInPart()](WorldRoot.md), this method does not detect
[BaseParts](BasePart.md) that **initially** intersect the shape.

If a hit is detected, a [RaycastResult](../datatypes/RaycastResult.md) is returned containing
the hit information. The [Distance](../datatypes/RaycastResult.md)
property represents the distance the shape has to travel to find a hit,
and the [Position](../datatypes/RaycastResult.md) property represents the
intersection point that causes the hit.

This method throws an error if it is passed a non-existent part, an
invalid direction, or a part with [Terrain](Terrain.md) geometry.


**Parameters**

- part (`BasePart`): The part whose shape is cast. The cast uses this part's geometry
(block, ball, mesh, and so on) and size; excessively large parts may
not be supported, and it cannot be a [Terrain](Terrain.md) part.


- direction (`Vector3`): Direction of the shapecast, with the magnitude representing the
maximum distance the shape can travel. The maximum distance is 1024
studs.


- params (`RaycastParams`): An object used to specify hit eligibility in the shapecast operation.
If not provided, default values are used where all other parts are
considered and [Terrain](Terrain.md) water is not ignored. The part being
cast is always excluded from the results.


- cframeOverride (`CFrame?`): The [CFrame](../datatypes/CFrame.md) from which the shape begins the cast. If not
provided, the part's own [CFrame](BasePart.md) is used.


- sizeOverride (`Vector3?`): The size of the cast shape. If not provided, the part's own
[Size](BasePart.md) is used. Every component must be finite and
greater than or equal to `0`, and the shape must not exceed the
maximum supported side length.


**Returns**

- result (`RaycastResult?`): Contains the result of the shapecast operation, or `nil` if no
eligible [BasePart](BasePart.md) or [Terrain](Terrain.md) cell was hit.


**Security:** None

**Thread Safety:** Unsafe

**Simulationaccess:** true

### WorldRoot:Spherecast

Casts a spherical shape in a given direction and returns a
[RaycastResult](../datatypes/RaycastResult.md) if the shape hits a [BasePart](BasePart.md) or
[Terrain](Terrain.md) cell.


Casts a spherical shape in a given direction and returns the first
collision with a [BasePart](BasePart.md) or [Terrain](Terrain.md) cell. This is
analogous to how [WorldRoot:Raycast()](WorldRoot.md) casts a linear ray in a
direction to find a collision, but it uses a 3D shape instead of a ray.

Unlike [WorldRoot:GetPartsInPart()](WorldRoot.md), this method does not detect
[BaseParts](BasePart.md) that **initially** intersect the shape.

If a hit is detected, a [RaycastResult](../datatypes/RaycastResult.md) is returned containing
the hit information. The [Distance](../datatypes/RaycastResult.md)
property represents the distance the shape has to travel to find a hit,
and the [Position](../datatypes/RaycastResult.md) property represents the
intersection point that causes the hit.

This method throws an error if it is passed invalid radius or direction
inputs.


**Code Samples:** ["worldroot---spherecast"]

**Parameters**

- position (`Vector3`): The initial position of the cast spherical shape.


- radius (`float`): The radius of the cast spherical shape in studs. The maximum radius is
256 studs.


- direction (`Vector3`): Direction of the shapecast, with the magnitude representing the
maximum distance the shape can travel. The maximum distance is 1024
studs.


- params (`RaycastParams`): An object used to specify hit eligibility in the shapecast operation.
If not provided, default values are used where all parts are
considered and [Terrain](Terrain.md) water is not ignored.


**Returns**

- result (`RaycastResult?`): Contains the result of the shapecast operation, or `nil` if no
eligible [BasePart](BasePart.md) or [Terrain](Terrain.md) cell was hit.


**Security:** None

**Thread Safety:** Safe

**Simulationaccess:** true

### WorldRoot:StepPhysics

Advances the simulation for parts in the world forward based on a
specified time increment and an optional set of
[BaseParts](BasePart.md).


Advances the simulation for parts in the world forward based on a
specified time increment and an optional set of [BasePart](BasePart.md). When a
set of parts is specified, only these parts will be simulated and all
other parts in the world will be treated as anchored. When this argument
is left out, all parts in the world will be included in the simulation.
The specified time increment can be any positive number, with larger
values increasing the runtime of the function. Depending on the value of
the time increment, the physics system may subdivide it into multiple
individual steps to maintain the accuracy and stability of the simulation.
Even if the function performs multiple substeps, the results of the
simulation will only be seen once the function completes. To visualize the
individual steps of a simulation, the function can be called once per
RenderStep via the [RunService.RenderStepped](RunService.md) event.


**Code Samples:** ["worldroot---stepphysics"]

**Parameters**

- dt (`float`): The amount of time that will be simulated. This argument must be a
positive number. Larger values will increase the runtime of this
function.


- parts (`Instances`): Optional array of parts that will be simulated. This set must contain
instances that are of type [BasePart](BasePart.md); any other types will be
ignored.


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### WorldRoot:UnregisterCollisionGroup

Unregisters the collision group for the given name in this world.


Unregisters the collision group for the given name in this world, with the
following behaviors:

- If an invalid name is provided, the method will not do anything.
- If the reserved name `"Default"` is provided **or** if the method is
  called from a client, it will throw an error.
- If there are any parts in the collision group when it is removed, those
  parts will still maintain the same collision group name. The physical
  behavior of parts in a removed group is undefined, so it's recommended
  to move any parts in a removed group to another group, such as the
  `"Default"` group.

Note that this method has a slight performance overhead based on the
number of [BaseParts](BasePart.md) in the world, so it's recommended
that you register all collision groups at edit time through the Studio
[editor](../../../workspace/collisions.md#collision-groups) and call this
method as infrequently as possible.


**Parameters**

- name (`string`): 

**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

**Simulationaccess:** true

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#worldroot) — 27 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
