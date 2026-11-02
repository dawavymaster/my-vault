---
title: Tuples — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: luau/tuples.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/luau/tuples.md
license: CC-BY-4.0 prose; MIT code samples
---

# Tuples

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/luau/tuples.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

A **tuple** is a list of values. Many [methods](functions.md#methods) and [callbacks](functions.md#callbacks) in the [Roblox Engine API](https://create.roblox.com/docs/reference/engine) accept and return multiple values, but the API Reference says "Tuple" instead of those values.

## Parameters

If a [method](functions.md#methods) or [callback](functions.md#callbacks) accepts a tuple as a parameter, then it accepts multiple values. For example, the API Reference shows that the [BindableFunction:Invoke()](../reference/engine/classes/BindableFunction.md) method accepts a "Tuple" as a parameter, so it accepts multiple arguments.

```lua
BindableFunction:Invoke(1, true, "string", Vector3.new(0, 0, 0))
```

## Returns

If a [method](functions.md#methods) or [callback](functions.md#callbacks) returns a tuple, then it returns multiple values. For example, the API Reference shows that the [Players:GetUserThumbnailAsync()](../reference/engine/classes/Players.md) method returns a "Tuple", so it returns multiple values. The first return value is a Content URL, and the second is a [boolean](booleans.md).

```lua
local Players = game:GetService("Players")

local userId = 156 -- builderman
local thumbType = Enum.ThumbnailType.HeadShot
local thumbSize = Enum.ThumbnailSize.Size420x420
local content, isReady = Players:GetUserThumbnailAsync(userId, thumbType, thumbSize)
print(content, isReady) -- rbxthumb://type=AvatarHeadShot&id=156&w=420&h=420 true
```

Related: [Subject index](../../Indexes/luau.md) · [Reference home](../../INDEX.md)
