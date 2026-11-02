---
title: HumanoidDescription:SetEmotes — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/HumanoidDescription/methods/HumanoidDescription:SetEmotes
owner: HumanoidDescription
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/HumanoidDescription.yaml
source_sha256: 931298b3b1c184fdb779a64e5e7ffd98f9dd0b972033f6a35265867d30df0a4e
member_sha256: f6e39db0e9093fb0283a58e5fe89f7ccea73e49c0961ef9f7b5cf6cce0ad638e
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HumanoidDescription.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# HumanoidDescription:SetEmotes — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HumanoidDescription.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#humanoiddescription) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
HumanoidDescription:SetEmotes(emotes: Dictionary) -> ()
```

Sets all of the emotes on this description.

**SetEmotes** sets all of the emotes on this description given a table
similar to that returned by
[GetEmotes](GetEmotes%20-%20method.md). It fires
[EmotesChanged](EmotesChanged%20-%20event.md)

#### Example

```lua
local emotes = {
    Salute = {3360689775}, -- Syntax note: can also use ["Salute"] = ...
    Agree = {4849487550},
    Disagree = {4849495710}
}
local hd = Instance.new("HumanoidDescription")
hd:SetEmotes(emotes)
```

See also:

- [HumanoidDescription System](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/characters/appearance.md),
  for more information on [HumanoidDescription](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HumanoidDescription.md).
- [AddEmote](AddEmote%20-%20method.md) and
  [RemoveEmote](RemoveEmote%20-%20method.md) which can modify
  the added emotes on an individual level
- [EmotesChanged](EmotesChanged%20-%20event.md), which fires
  when this function is called

### Parameters

**emotes** — `Dictionary`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A dictionary of emotes where the key is the emote name and the value
is an array of emote asset IDs. Example:

```lua
{
    Salute = {3360689775},
    Agree = {4849487550},
    Disagree = {4849495710}
}
```

.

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
    "AvatarAppearance"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HumanoidDescription.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/HumanoidDescription#SetEmotes) · [Exact member record](../../../Records/Members/29fbd55974d237c587c3.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
