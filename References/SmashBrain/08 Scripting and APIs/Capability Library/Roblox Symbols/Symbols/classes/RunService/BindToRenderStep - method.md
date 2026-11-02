---
title: RunService:BindToRenderStep — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/RunService/methods/RunService:BindToRenderStep
owner: RunService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/RunService.yaml
source_sha256: b522390159a1a4f16b748fd5db7c7d0d14973256d08ab3e26a4134f3d6d54adb
member_sha256: c0920f5613dc8f69552c97f93886cdd0865c6ba858a6ee847729d2f6da8f520e
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RunService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# RunService:BindToRenderStep — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/RunService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#runservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
RunService:BindToRenderStep(name: string, priority: int, function: Function) -> ()
```

Given a string name of a function and a priority, this method binds the
function to [RunService.PreRender](PreRender%20-%20event.md).

The `BindToRenderStep()` function binds a custom function to be called at
a specific time during the render step. There are three main arguments:
`name`, `priority`, and what `function` to call.

As it is linked to the client's rendering process, `BindToRenderStep()`
can only be called on the client.

##### Name

The `name` parameter is a label for the binding and can be used with
[RunService:UnbindFromRenderStep()](UnbindFromRenderStep%20-%20method.md) if the binding is no longer
needed.

```lua
local RunService = game:GetService("RunService")

local function functionToBind() end

-- Bind the function above to the binding named "tempBinding"
RunService:BindToRenderStep("tempBinding", 1, functionToBind)
-- Unbind the function bound to "tempBinding"
RunService:UnbindFromRenderStep("tempBinding")
```

##### Priority

The `priority` of the binding is an integer; it determines when during the
render step to call the custom function. The lower this number, the sooner
the custom function will be called. If two bindings have the same
priority, the engine will randomly pick one to run first. The default
control scripts run with these specific priorities:

- Player Input: `100`
- Camera Controls: `200` For convenience; the [RenderPriority](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RenderPriority.md) enum
  can be used to determine the integer value to set a binding. For
  example, to make a binding right before the default camera update,
  simply subtract `1` from the camera priority level.

When using [RenderPriority](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RenderPriority.md), remember to use `.Value` at the end of
the desired enum. [RunService:BindToRenderStep()](BindToRenderStep%20-%20method.md) will not work if
just the enum is used on its own.

```lua
local RunService = game:GetService("RunService")

local function beforeCamera(delta)
	-- Code in here will run before the default camera script
end

RunService:BindToRenderStep("Before camera", Enum.RenderPriority.Camera.Value - 1, beforeCamera)
```

##### Custom Function and Delta Time

The last argument (`function`) is the custom function to call. This
function will be passed one parameter called `deltaTime` which shows how
much time passed between the beginning of the previous render step and the
beginning of the current render step.

All rendering updates will wait until the code in the render step
finishes. Make sure that any code called by `BindToRenderStep()` runs
quickly and efficiently; if code takes too long, the experience visuals
will be choppy.

### Parameters

**name** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Label for the binding which can be used with
[Unbind](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/RunService.md) if the binding is no longer needed.

**priority** — `int`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Priority of the binding as an integer; it determines when during the
render step to call the custom function. The lower this number, the
sooner the custom function will be called. If two bindings have the
same priority, the engine will randomly pick one to run first.

**function** — `Function`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The custom function being bound.

### Returns

**Result 1** — `()`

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

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "RunService-BindToRenderStep",
  "runservice-custom-function",
  "runservice-unbindfromrenderstep"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RunService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/RunService#BindToRenderStep) · [Exact member record](../../../Records/Members/1930ffa003594218106d.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
