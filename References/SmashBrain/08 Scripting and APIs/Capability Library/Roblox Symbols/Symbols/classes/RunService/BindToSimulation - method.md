---
title: RunService:BindToSimulation — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/RunService/methods/RunService:BindToSimulation
owner: RunService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/RunService.yaml
source_sha256: b522390159a1a4f16b748fd5db7c7d0d14973256d08ab3e26a4134f3d6d54adb
member_sha256: aec36652ac3e36e54474e62716c61ed02d527523443eedf5a2fd6d5a8aca5a44
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RunService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# RunService:BindToSimulation — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/RunService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#runservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
RunService:BindToSimulation(function: Function, frequency: StepFrequency = Hz30, priority: int = 2000) -> RBXScriptConnection
```

Binds a custom function to be called at a fixed frequency which is
independent of the frame rate.

`BindToSimulation()` binds a custom function to be called at a fixed
frequency which is independent of the frame rate. In the server authority
model, bound functions will also get called when the client needs to
resimulate. This method is only available when
[Workspace.UseFixedSimulation](../Workspace/UseFixedSimulation%20-%20property.md) is enabled.

Note that since the bound function is meant for physics controllers and
prediction, an error will trigger if you read or write from unsynchronized
properties or call an unsynchronized method. This error is meant to help
guide you in writing a pure, synchronized simulation.

To synchronize inaccessible properties, you should store the relevant data
in [attributes](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/studio/properties.md) and
update the relevant property in
[PostSimulation](PostSimulation%20-%20event.md) or
[RenderStepped](RenderStepped%20-%20event.md) by reading from attributes.
This will leverage attribute synchronization to keep the property fully
synchronized through the rollback mechanism.

### Parameters

**function** — `Function`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The function to call. This function will be passed one parameter
called `deltaTime` which shows how much time passed between the
beginning of the previous simulation step and the beginning of the
current simulation step.

**frequency** — `StepFrequency` — [StepFrequency](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/StepFrequency.md)

Default field: `"Hz30"`.

Optional [StepFrequency](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/StepFrequency.md) value indicating the frequency at which
to call the bound function. If not provided, the default frequency
will be used.

**priority** — `int`

Default field: `2000`.

Optional priority of the binding as an integer; it determines the
order in which bound functions are called within a simulation step.
Lower numbers are called first. If two bindings have the same
priority, the order between them is unspecified. Defaults to 2000.

### Returns

**Result 1** — `RBXScriptConnection` — [RBXScriptConnection](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RBXScriptConnection.md)

An [RBXScriptConnection](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RBXScriptConnection.md) that can be disconnected to unbind
the function from the simulation step.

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
  "RunService-BindToSimulation"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RunService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/RunService#BindToSimulation) · [Exact member record](../../../Records/Members/b8f89dfe629eab0b377c.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
