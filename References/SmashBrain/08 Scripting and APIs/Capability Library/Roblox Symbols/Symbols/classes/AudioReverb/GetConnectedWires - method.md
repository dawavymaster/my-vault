---
title: AudioReverb:GetConnectedWires — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AudioReverb/methods/AudioReverb:GetConnectedWires
owner: AudioReverb
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AudioReverb.yaml
source_sha256: 69038b3e1d2357c739ea085ac57c7300a1c268da30ecb70c097d5da46c76e5f9
member_sha256: 2394d280290c2f4ad62b0c2f76f65f50b952a3710770ba0e014d216d95cf70f8
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioReverb.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AudioReverb:GetConnectedWires — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioReverb.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#audioreverb) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AudioReverb:GetConnectedWires(pin: string) -> List<Wire>
```

Returns an array of [Wires](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Wire.md) that are connected to the specified
pin.

Returns an array of [Wires](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Wire.md) that are connected to the specified
pin. [AudioReverb](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioReverb.md) has one "Input" pin and one "Output" pin.

### Parameters

**pin** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

An input or output pin on this instance

### Returns

**Result 1** — `List<Wire>` — [Wire](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Wire.md)

An array of [Wires](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Wire.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Audio"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioReverb.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AudioReverb#GetConnectedWires) · [Exact member record](../../../Records/Members/e170946ffd5149938c84.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
