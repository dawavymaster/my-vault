---
title: CollectionService:CreateCollection — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/CollectionService/methods/CollectionService:CreateCollection
owner: CollectionService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/CollectionService.yaml
source_sha256: 8525cc659c47d3365a705a7924698befbc3f52488ce84185c73b601a3c5e86a3
member_sha256: e3f0f7e19edeff80951d38fac0059ba19f47ae796a5cbdc6d7d5ea1c8a686b1e
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CollectionService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# CollectionService:CreateCollection — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CollectionService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#collectionservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
CollectionService:CreateCollection(query: string, root: Instance = nil) -> Collection
```

Creates a [Collection](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Collection.md) that tracks every instance matching a
query.

This method creates a [Collection](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Collection.md), a **live, query-based group**
of instances. Unlike tag-based methods such as
[GetTagged()](GetTagged%20-%20method.md) which return a fixed
array at the moment they are called, a [Collection](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Collection.md) continuously
tracks which instances match `query` and notifies you as instances enter
and leave the result set.

The `query` string is a CSS-inspired selector that follows the same
selector conventions used by
[QueryDescendants()](../Instance/QueryDescendants%20-%20method.md) and the
[StyleRule](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StyleRule.md) styling selectors. Filters stack conjunctively,
combinators express hierarchy, and comma-separated selectors form a union:

- `ClassName` — Instances of that class (uses
  [IsA()](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md)), for example `Part` or `Model`.
- `#Name` — Instances with a matching [Name](../Instance/Name%20-%20property.md).
- `.Tag` — Instances carrying a [CollectionService](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CollectionService.md) tag.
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
  [Destroy()](../../datatypes/Collection/Destroy%20-%20method.md) or its `root` is destroyed.
- Lifecycle callbacks are queued rather than invoked synchronously, so a
  newly assigned `OnAdded` may fire on a later resumption point rather
  than during the assignment itself.

### Parameters

**query** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A selector string describing which instances to match. See the
description for the supported syntax.

**root** — `Instance`

Default field: `"nil"`.

The instance whose descendants are searched. Pass this to restrict the
search to a subtree, such that instances outside that subtree never
match and an instance is removed from the collection if it is
reparented out of `root`. Defaults to [Workspace](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Workspace.md) when omitted.

### Returns

**Result 1** — `Collection` — [Collection](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Collection.md)

A [Collection](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Collection.md) that reactively tracks the instances matching
`query`.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Basic"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CollectionService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/CollectionService#CreateCollection) · [Exact member record](../../../Records/Members/c6141206651530947b2d.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
