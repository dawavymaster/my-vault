---
title: Collection — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-datatype
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/datatypes/Collection.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Collection.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Collection

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Collection.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A live, query-based group of instances returned by
[CollectionService:CreateCollection()](../classes/CollectionService.md).


A `Collection` is a live, query-based group of instances created by
[CollectionService:CreateCollection()](../classes/CollectionService.md) using a selector string and an
optional root instance. From then on, membership is **automatic** such that an
instance is added the moment it matches the query and removed the moment it
stops matching. You never add or remove instances manually.

You can interact with a `Collection` by assigning **callbacks** to it. Rather
than connecting a signal for each instance and remembering to disconnect it,
you declare behavior once on the collection and it is applied to every
matching instance for you. The collection owns those connections and tears
them down automatically when an instance leaves the set. See the accompanying
code sample for a collection that uses each kind of callback together.

A collection's lifetime is tied to the root instance passed to
[CreateCollection()](../classes/CollectionService.md) (defaulting to
[Workspace](https://create.roblox.com/docs/reference/engine/classes/Workspace.md%29). When that root is destroyed or when you call
[Destroy()](Collection.md), the collection is torn down.

#### Callback Assignment Syntax

Callbacks are assigned as fields on the collection using function-statement
syntax, which reads like the contents of a [ModuleScript](../classes/ModuleScript.md). Both of the
following forms are equivalent and assign through the collection's overloaded
`__newindex`:

```lua
local CollectionService = game:GetService("CollectionService")

local collection = CollectionService:CreateCollection("Part")

function collection.OnAdded(instance)

end
```

```lua
local CollectionService = game:GetService("CollectionService")

local collection = CollectionService:CreateCollection("Part")

collection.OnAdded = function(instance)

end
```

Each callback can be **assigned only once**; reassigning the same callback
raises an error. This keeps a collection's behavior declarative at its
definition so that it cannot be silently replaced elsewhere.

#### Core Members and Aliases

`OnAdded`, `OnRemoved`, and [ForEach()](Collection.md) are the
collection's primitive members:

- `OnAdded(instance: Instance)` — Fires when an instance begins matching the
  query. When you first assign `OnAdded`, it **immediately fires once for
  every instance already in the collection**, so a single callback handles
  both current and future members.
- `OnRemoved(instance: Instance)` — Fires when an instance that was in the
  collection stops matching, for example its tag is removed, it is reparented
  out of the collection's root, it is destroyed, or the collection's
  [Enabled](Collection.md) property is set to `false`.
- [ForEach()](Collection.md) — Imperatively iterates the
  instances currently in the collection, operating on a snapshot taken at call
  time.

A collection can also bind a callback to non-deprecated [RunService](../classes/RunService.md)
steps through **aliases** which exist for performance as well as convenience:

<table>
<thead>
  <tr>
    <th>Collection Callback</th>
    <th>Equivalent</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td><code>OnHeartbeat</code></td>
	<td><code>Class.RunService.Heartbeat</code></td>
  </tr>
  <tr>
    <td><code>OnPreRender</code></td>
	<td><code>Class.RunService.PreRender</code></td>
  </tr>
  <tr>
    <td><code>OnPreAnimation</code></td>
	<td><code>Class.RunService.PreAnimation</code></td>
  </tr>
  <tr>
    <td><code>OnPreSimulation</code></td>
	<td><code>Class.RunService.PreSimulation</code></td>
  </tr>
  <tr>
    <td><code>OnPostSimulation</code></td>
	<td><code>Class.RunService.PostSimulation</code></td>
  </tr>
  <tr>
    <td><code>OnSimulate</code></td>
	<td><code>Class.RunService:BindToSimulation()</code></td>
  </tr>
</tbody>
</table>

The collection subscribes to each [RunService](../classes/RunService.md) event **once** and
dispatches to its members internally, rather than every instance holding its
own connection. The callback fires once per step **for each instance** in the
collection and receives the instance followed by the step's `deltaTime`:

```lua
local CollectionService = game:GetService("CollectionService")

local collection = CollectionService:CreateCollection("Part")

function collection.OnHeartbeat(instance, deltaTime)

end
```

#### Event, Property, and Attribute Wrappers

Beyond the [RunService](../classes/RunService.md) aliases, a collection can wrap any signal on its
member instances. In these callbacks, `X` stands for the name of an **event**,
**property**, or **attribute**.

- `function collection.OnX(instance, ...)` wraps the `X` event on each member
  and the callback receives the instance followed by that event's arguments.
  For example, `OnTouched` wraps [BasePart.Touched](../classes/BasePart.md).

  ```lua
  local CollectionService = game:GetService("CollectionService")

  local collection = CollectionService:CreateCollection("Part")

  function collection.OnTouched(part, otherPart)
  	print(part, otherPart)
  end
  ```

- `function collection.OnPropertyChanged.X(instance)` fires when property `X`
  changes on a member, equivalent to connecting
  [GetPropertyChangedSignal()](../classes/Instance.md) on
  each instance.

  ```lua
  local CollectionService = game:GetService("CollectionService")

  local collection = CollectionService:CreateCollection("Part")

  function collection.OnPropertyChanged.Color(instance)
  	print(instance)
  end
  ```

- `function collection.OnAttributeChanged.X(instance)` fires when attribute
  `X` changes on a member, equivalent to
  [GetAttributeChangedSignal()](../classes/Instance.md).

  ```lua
  local CollectionService = game:GetService("CollectionService")

  local collection = CollectionService:CreateCollection("Humanoid")

  function collection.OnAttributeChanged.CharacterHealth(instance)
  	print(instance)
  end
  ```

Note that a single collection can match instances of different classes, so a
wrapped signal may not apply to every member:

- If a member does **not** have the signal or property named by the callback,
  that member **silently ignores** the assignment. For example, a collection
  matching both [Part](../classes/Part.md) and [Folder](../classes/Folder.md) can safely define `OnTouched`,
  but only the [Parts](../classes/Part.md) respond.
- If a callback names an event or property that exists **nowhere** in the API
  (for example a misspelled `OnToched`), an error is raised at assignment
  time.

#### Typing and Autocomplete

When the query constrains the class of its matches, the collection is typed
accordingly and callbacks are typed to match. For example,
[CreateCollection("Part.TagName")](../classes/CollectionService.md)
yields a collection whose callbacks receive a [Part](../classes/Part.md), and autocomplete
only suggests callbacks relevant to that class (so
`collection.OnTouched(part: Part, other: BasePart)` is suggested, but not for
a query that cannot match a [BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md%29). When no type can be inferred
from the query, the first argument defaults to [Instance](../classes/Instance.md).


**Code Samples:** ["Collection-Overview"]

## Properties

### Collection.Enabled

Controls whether the collection is actively tracking instances and firing
callbacks.


Defaults to `true`. Setting this to `false` fires `OnRemoved` for every
instance currently in the collection and stops all of its callbacks.
Setting it back to `true` re-evaluates the query and fires `OnAdded` again
for every matching instance. Assigning a non-boolean value raises an
error.


**Type:** bool

## Methods

### Collection:ForEach

Invokes a function once for each instance currently in the collection.


Iterates over the instances currently in the collection, calling
`callback` with each one. `ForEach()` operates on a snapshot taken at call
time, so it is safe to add, remove, or destroy instances from within the
callback; instances that begin matching during iteration are not visited.
Calling `ForEach()` after the collection has been destroyed raises an
error.


**Parameters**

- callback (`function`): A function called with each instance currently in the collection.


### Collection:Destroy

Destroys the collection, stopping all tracking and callbacks.


Stops firing the collection's callbacks, releases the connections it
manages on its members, and empties its set of instances. After a
collection is destroyed, calling [ForEach()](Collection.md)
raises an error. A collection is also destroyed automatically when the
root passed to
[CreateCollection()](../classes/CollectionService.md) is
destroyed.

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20datatypes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Datatypes.md#collection) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
