---
title: Debris — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Debris.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Debris.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Debris

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Debris.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Allows scheduling the guaranteed destruction of an object without yielding.


The **Debris** service allows scheduling guaranteed destruction of an object
without yielding.

#### Advantages

Besides creating a bit of a mess, objects that are no longer required can use
up system memory and cause an experience to run slower over time. For this
reason, it's always advised to call [Instance:Destroy()](Instance.md) on objects you
no longer need. In some cases, however, an object may have a specific period
of utility before it can be destroyed.

Consider a wall being smashed into individual bricks. If you want a brick to
linger for 3 seconds before being destroyed, you can use the following code:

```lua
task.wait(3)
brick:Destroy()
```

However, waiting causes the thread to yield which may be undesired. To avoid
yielding, a callback function can be scheduled to run on a new thread after 3
seconds:

```lua
task.delay(3, function()
	brick:Destroy()
end)
```

Or in one line:

```lua
task.delay(3, brick.Destroy, brick)
```

While this now avoids yielding, it has a potential drawback in that the
scheduled callback will never run if the script is disabled or destroyed
before the callback runs.

This is where [Debris](Debris.md) has a specific advantage, as it does not yield
the current thread and runs outside the context of the script, guaranteeing
the instance is eventually destroyed even if the script is disabled or
destroyed. The following code does not yield and guarantees the instance will
be destroyed:

```lua
Debris:AddItem(brick, 3)
```

Note that [Debris](Debris.md) has a hardcoded maximum of 1,000 objects, so if more
than 1,000 items are added, the oldest debris will be destroyed instantly to
make room for new debris.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service"]

**Memory Category:** Instances

**Code Samples:** ["Debris-AddItem"]

## Properties

### Debris.MaxItems

The maximum number of items that can be assigned to the [Debris](Debris.md)
service at one time.


The maximum number of items that can be assigned to the Debris service at
one time.

If this number is exceeded, objects are automatically destroyed in order
from oldest to newest until the amount is less than or equal to MaxItems.

This property is currently restricted and will error if set. The value is
hardcoded to 1,000 items.


**Type:** int

**Tags:** ["Deprecated"]

**Deprecation Message:** This property is deprecated and should not be used in new work.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

## Methods

### Debris:AddItem

Schedules a given [Instance](Instance.md) for destruction within the specified
lifetime.


Schedules a given [Instance](Instance.md) for destruction within the specified
lifetime. After the `lifetime` argument has elapsed, the object is
destroyed in the same manner as [Instance:Destroy()](Instance.md). Note that the
`lifetime` argument is optional and defaults to 10 seconds.

Note that [Debris](Debris.md) has a hardcoded maximum of 1,000 objects, so if
more than 1,000 items are added, the oldest debris will be destroyed
instantly to make room for new debris. This means you should treat the
`lifetime` parameter as a **maximum** lifetime, not an exact lifetime.


**Code Samples:** ["Debris-AddItem"]

**Parameters**

- item (`Instance`): The [Instance](Instance.md) to add to [Debris](Debris.md).


- lifetime (`double`): Number of seconds before the [Instance](Instance.md) should be destroyed.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### Debris:addItem

**Parameters**

- item (`Instance`): 

- lifetime (`double`): 

**Returns**

- result (`()`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This function is a deprecated variant of `Class.Debris:AddItem()` which
should be used instead.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20D-F.md#debris) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
