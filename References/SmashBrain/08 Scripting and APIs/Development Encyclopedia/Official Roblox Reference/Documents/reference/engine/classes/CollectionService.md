---
title: CollectionService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/CollectionService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CollectionService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CollectionService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CollectionService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A service which manages instance collections using assigned tags.


`CollectionService` manages groups (collections) of instances with **tags**.
Tags are sets of strings applied to instances that replicate from the server
to the client. They are also serialized when places are saved.

The primary use of `CollectionService` is to register instances with specific
tags that you can use to extend their behavior. If you find yourself adding
the same script to many different instances, a script that uses
`CollectionService` may be better.

Tags can be added or removed through this class' methods such as
[AddTag()](CollectionService.md) or
[RemoveTag()](CollectionService.md). They can also be managed
directly in Studio through the
[Tags](../../../studio/properties.md#instance-tags) section of an instance's
properties.

##### Replication

When tags replicate, **all tags on an instance replicate at the same time**.
Therefore, if you set a tag on an instance from the client then add/remove a
**different** tag on the same instance from the server, the client's local
tags on the instance are overwritten. In
[StreamingEnabled](Workspace.md) places, instances can be
unloaded as they leave the client's streamed area. If such an instance
re-enters the streamed area, properties and tags will be re-synchronized from
the server. This can cause changes made by [LocalScripts](LocalScript.md) to
be overwritten/removed.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service"]

**Memory Category:** Instances

## Methods

### CollectionService:AddTag

Applies a tag to an [Instance](Instance.md).


This method applies a tag to an [Instance](Instance.md), doing nothing if the tag
is already applied to that instance. Successfully adding a tag will fire a
signal created by
[GetInstanceAddedSignal()](CollectionService.md)
with the given tag.

##### Warnings

- An instance's tags that were added client-side will be dropped if the
  server later adds or removes a tag on that instance because the server
  replicates all tags together and overwrites previous tags.

- When tagging an instance, it is common that some resources are used to
  give the tag its functionality, for example event connections or tables.
  To prevent memory leaks, it's a good idea to clean these up (disconnect,
  set to `nil`, etc.) when no longer needed for a tag. Do this when
  calling [RemoveTag()](CollectionService.md), calling
  [Instance:Destroy()](Instance.md) or in a function connected to a signal
  returned by
  [GetInstanceRemovedSignal()](CollectionService.md).


**Parameters**

- instance (`Instance`): The [Instance](Instance.md) to apply the tag to.


- tag (`string`): The tag string to apply to the instance.


**Returns**

- result (`()`): 

**Tags:** ["CustomLuaState"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### CollectionService:CreateCollection

Creates a [Collection](../datatypes/Collection.md) that tracks every instance matching a
query.


This method creates a [Collection](../datatypes/Collection.md), a **live, query-based group**
of instances. Unlike tag-based methods such as
[GetTagged()](CollectionService.md) which return a fixed
array at the moment they are called, a [Collection](../datatypes/Collection.md) continuously
tracks which instances match `query` and notifies you as instances enter
and leave the result set.

The `query` string is a CSS-inspired selector that follows the same
selector conventions used by
[QueryDescendants()](Instance.md) and the
[StyleRule](StyleRule.md) styling selectors. Filters stack conjunctively,
combinators express hierarchy, and comma-separated selectors form a union:

- `ClassName` — Instances of that class (uses
  [IsA()](https://create.roblox.com/docs/reference/engine/classes/Instance.md%29), for example `Part` or `Model`.
- `#Name` — Instances with a matching [Name](Instance.md).
- `.Tag` — Instances carrying a [CollectionService](CollectionService.md) tag.
- `[Property = value]` — Instances whose property equals a value.
- `[$Attribute]` or `[$Attribute = value]` — Instances that have an
  attribute, optionally matching a value.
- `A > B` (direct child) and `A >> B` (any descendant) combinators.
- `:has(...)` and `:not(...)` pseudoclasses.

The rightmost selector in a chain identifies the matched instance, so
`Folder > Part` tracks the parts, not the folders.

```lua
local CollectionService = game:GetService("CollectionService")

-- Track every Part tagged "KillBrick" anywhere under Workspace
local killBricks: Collection = CollectionService:CreateCollection("Part.KillBrick")

-- When a part joins the collection, make it glow red
-- OnAdded fires once for each part already matching, then again for each new match
function killBricks.OnAdded(brick: Part)
	brick.Material = Enum.Material.Neon
	brick.Color = Color3.new(1, 0, 0)
end

-- Kill any humanoid that touches a matched part
function killBricks.OnTouched(brick: Part, otherPart: BasePart)
	local character: Instance? = otherPart.Parent
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if humanoid then
		humanoid.Health = 0
	end
end

-- Fires when a part stops matching (tag removed, reparented out, or destroyed)
function killBricks.OnRemoved(brick: Part)
	print("Deactivating", brick:GetFullName())
end
```

#### Notes

- The collection remains active until you call
  [Destroy()](../datatypes/Collection.md) or its `root` is destroyed.
- Lifecycle callbacks are queued rather than invoked synchronously, so a
  newly assigned `OnAdded` may fire on a later resumption point rather
  than during the assignment itself.


**Parameters**

- query (`string`): A selector string describing which instances to match. See the
description for the supported syntax.


- root (`Instance`): The instance whose descendants are searched. Pass this to restrict the
search to a subtree, such that instances outside that subtree never
match and an instance is removed from the collection if it is
reparented out of `root`. Defaults to [Workspace](Workspace.md) when omitted.


**Returns**

- result (`Collection`): A [Collection](../datatypes/Collection.md) that reactively tracks the instances matching
`query`.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### CollectionService:GetAllTags

Returns an array of all tags in the experience.


Returns an array of all tags that currently have at least one tagged
instance inside the [DataModel](DataModel.md). The returned array does not
guarantee any particular ordering.

A tag appears in the result as soon as any instance bearing it enters the
[DataModel](DataModel.md) (for example by being parented to [Workspace](https://create.roblox.com/docs/reference/engine/classes/Workspace.md%29),
and it is removed from the result once the last instance with that tag
leaves the [DataModel](DataModel.md) or has the tag removed. This means calling
`GetAllTags()` immediately after removing the last instance with a given
tag will no longer include that tag.


**Returns**

- result (`Array`): An array of all tags that currently have at least one tagged instance
in the [DataModel](DataModel.md).


**Security:** None

**Thread Safety:** Safe

**Capabilities:** ["Basic"]

### CollectionService:GetCollection

Returns all instances of a given class which are in the [DataModel](DataModel.md).


This function returns all instances of a given class which are in the
[DataModel](DataModel.md). Only works for [Configuration](Configuration.md),
[CustomEvent](CustomEvent.md), [CustomEventReceiver](CustomEventReceiver.md), [Dialog](Dialog.md), and
[VehicleSeat](VehicleSeat.md).


**Code Samples:** ["CollectionService-GetCollection1"]

**Parameters**

- class (`string`): The class type to retrieve instances of.


**Returns**

- result (`Instances`): An array of all instances of the specified class in the
[DataModel](DataModel.md).


**Tags:** ["Deprecated"]

**Deprecation Message:** This item has been superseded by a `Class.CollectionService` tagging
method. The equivalent function using the new method is
`Class.CollectionService:GetTagged()` which should be used in new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### CollectionService:GetInstanceAddedSignal

Returns a signal that fires when a given tag is added to an instance.


Given a tag (string), this method returns a signal which fires under two
conditions:

- The tag is assigned to an instance within the [DataModel](DataModel.md) using
  [CollectionService:AddTag()](CollectionService.md) or [Instance:AddTag()](Instance.md).

- An instance with the given tag is added as a descendant of the
  [DataModel](DataModel.md), for example by setting [Instance.Parent](Instance.md) or
  similar.

Subsequent calls to this method with the same tag return the same signal
object. Consider also calling
[GetTagged()](CollectionService.md) to get a list of
instances that already have a tag (and thus won't fire the event if they
already are in the [DataModel](https://create.roblox.com/docs/reference/engine/classes/DataModel.md%29).

See also
[GetInstanceRemovedSignal()](CollectionService.md)
which returns an event that fires under similar conditions.


**Code Samples:** ["Deadly-Bricks-using-CollectionService"]

**Parameters**

- tag (`string`): The tag to watch for.


**Returns**

- result (`RBXScriptSignal`): An event that fires when you add the tag to an instance.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### CollectionService:GetInstanceRemovedSignal

Returns a signal that fires when a given tag is removed from an instance.


Given a tag (string), this method returns a signal which fires under two
conditions:

- The tag is removed from an instance within the [DataModel](DataModel.md) using
  [CollectionService:RemoveTag()](CollectionService.md) or [Instance:RemoveTag()](Instance.md).

- An instance with the given tag is removed as a descendant of the
  [DataModel](DataModel.md), for example by un‑setting [Instance.Parent](Instance.md) or
  similar.

Subsequent calls to this method with the same tag return the same signal
object. The signal is useful for cleaning up resources used by instances
that once had tags, such as disconnecting connections.

See also
[GetInstanceAddedSignal()](CollectionService.md)
which returns an event that fires under similar conditions.


**Code Samples:** ["Deadly-Bricks-using-CollectionService"]

**Parameters**

- tag (`string`): The tag to watch for.


**Returns**

- result (`RBXScriptSignal`): An event that fires when you remove the tag from an instance.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### CollectionService:GetTagged

Returns an array of instances in the game with a given tag.


This method returns an array of instances with a given tag which are
descendants of the [DataModel](DataModel.md). Removing a tag using
[CollectionService:RemoveTag()](CollectionService.md) or [Instance:RemoveTag()](Instance.md)
ensures this method does not return them.

If you want to detect all instances with a tag, both present **and**
future, use this method to iterate over instances while also making a
connection to a signal returned by
[GetInstanceAddedSignal()](CollectionService.md).

This method does not guarantee any ordering of the returned instances.
Additionally, it's possible that instances can have the given tag assigned
to them but not be a descendant of the [DataModel](DataModel.md), for example its
parent is `nil`; this method will not return such instances.


**Code Samples:** ["Deadly-Bricks-using-CollectionService"]

**Parameters**

- tag (`string`): The tag to search for.


**Returns**

- result (`Instances`): An array of all instances with the tag.


**Security:** None

**Thread Safety:** Safe

**Capabilities:** ["Basic"]

### CollectionService:GetTags

Gets an array of all tags applied to a given instance.


Given an [Instance](Instance.md), this method returns an array of strings which
are the tags applied to the instance.

This method is useful when you want to do something with multiple instance
tags at once, but it's inefficient to check for the existence of a single
tag. For this, use [HasTag()](CollectionService.md) to check
for a single tag.


**Code Samples:** ["Using-Tags-and-CollectionService"]

**Parameters**

- instance (`Instance`): The instance whose tags should be returned.


**Returns**

- result (`Array`): An array of strings which are the tags applied to the given instance.


**Tags:** ["CustomLuaState"]

**Security:** None

**Thread Safety:** Safe

**Capabilities:** ["Basic"]

### CollectionService:HasTag

Check whether an instance has a given tag.


This method returns whether a given [Instance](Instance.md) has a tag.

By extension, any tags returned by a call to
[GetTags()](CollectionService.md) on an instance will return
`true` when used with this method.


**Code Samples:** ["Using-Tags-and-CollectionService"]

**Parameters**

- instance (`Instance`): The instance to check for the presence of a tag.


- tag (`string`): The tag to check for.


**Returns**

- result (`boolean`): Whether the instance has the tag.


**Tags:** ["CustomLuaState"]

**Security:** None

**Thread Safety:** Safe

**Capabilities:** ["Basic"]

### CollectionService:RemoveTag

Removes a tag from an instance.


This method removes a tag from an instance. Successfully removing a tag
will fire a signal created by
[GetInstanceRemovedSignal()](CollectionService.md)
with the given tag.

When removing a tag, it's common that some resources are used to give the
tag its functionality, for example event connections or tables. To prevent
memory leaks, it's a good idea to clean these up (disconnect, set to
`nil`, etc.) when no longer needed for a tag.


**Code Samples:** ["Using-Tags-and-CollectionService"]

**Parameters**

- instance (`Instance`): The instance to remove the tag from.


- tag (`string`): The tag to remove from the instance.


**Returns**

- result (`()`): 

**Tags:** ["CustomLuaState"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

## Events

### CollectionService.ItemAdded

Fires when a [Configuration](Configuration.md), [CustomEvent](CustomEvent.md),
[CustomEventReceiver](CustomEventReceiver.md), [Dialog](Dialog.md), or [VehicleSeat](VehicleSeat.md) is
added to the [DataModel](DataModel.md).


This function fires when a [Configuration](Configuration.md), [CustomEvent](CustomEvent.md),
[CustomEventReceiver](CustomEventReceiver.md), [Dialog](Dialog.md), or [VehicleSeat](VehicleSeat.md) is
added to the [DataModel](DataModel.md).


**Code Samples:** ["CollectionService-ItemAdded1"]

**Parameters**

- instance (`Instance`): The instance that was added to the [DataModel](DataModel.md).


**Tags:** ["Deprecated"]

**Deprecation Message:** This item has been superseded by a `Class.CollectionService` tagging
method. There is currently no means of checking when a tag is added.


**Security:** None

**Capabilities:** ["Basic"]

### CollectionService.ItemRemoved

Fires when a [Configuration](Configuration.md), [CustomEvent](CustomEvent.md),
[CustomEventReceiver](CustomEventReceiver.md), [Dialog](Dialog.md), or [VehicleSeat](VehicleSeat.md) is
removed from the [DataModel](DataModel.md).


This function fires when a [Configuration](Configuration.md), [CustomEvent](CustomEvent.md),
[CustomEventReceiver](CustomEventReceiver.md), [Dialog](Dialog.md), or [VehicleSeat](VehicleSeat.md) is
removed from the [DataModel](DataModel.md).


**Code Samples:** ["CollectionService-ItemRemoved1"]

**Parameters**

- instance (`Instance`): The instance that was removed from the [DataModel](DataModel.md).


**Tags:** ["Deprecated"]

**Deprecation Message:** This item has been superseded by a `Class.CollectionService` tagging
method. There is currently no means of checking when a tag is removed.


**Security:** None

**Capabilities:** ["Basic"]

### CollectionService.TagAdded

Fires when a tag is added to an instance and the added tag is the only
occurrence of that tag in the place.


This event fires when a tag transitions from being unused to being in use
— specifically, when a tag is applied to an instance inside the
[DataModel](DataModel.md) and no other instance in the [DataModel](DataModel.md)
previously had that tag. The event passes the tag name as its parameter.

`TagAdded` fires once per tag lifetime, not once per instance. To detect
every individual instance that receives a particular tag, use
[GetInstanceAddedSignal()](CollectionService.md)
instead.

The event fires asynchronously (deferred to the next resumption point),
not synchronously inside the [AddTag()](CollectionService.md)
call that triggered it.


**Parameters**

- tag (`string`): The name of the tag that entered use.


**Security:** None

**Capabilities:** ["Basic"]

### CollectionService.TagRemoved

Fires when a tag is removed from an instance and the removed tag is no
longer used anywhere in the place.


This event fires when the last instance bearing a given tag leaves the
[DataModel](DataModel.md) or has the tag removed, meaning no instance in the
[DataModel](DataModel.md) still carries that tag. The event passes the tag name as
its parameter.

`TagRemoved` fires once per tag lifetime, not once per instance. To detect
every individual instance that loses a particular tag, use
[GetInstanceRemovedSignal()](CollectionService.md)
instead.

The event fires asynchronously (deferred to the next resumption point),
not synchronously inside the removal operation that triggered it.


**Parameters**

- tag (`string`): The name of the tag that is no longer in use.


**Security:** None

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#collectionservice) — 14 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
