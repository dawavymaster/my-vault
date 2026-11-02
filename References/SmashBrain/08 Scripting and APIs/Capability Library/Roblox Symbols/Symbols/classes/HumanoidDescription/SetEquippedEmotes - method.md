---
title: HumanoidDescription:SetEquippedEmotes — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/HumanoidDescription/methods/HumanoidDescription:SetEquippedEmotes
owner: HumanoidDescription
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/HumanoidDescription.yaml
source_sha256: 931298b3b1c184fdb779a64e5e7ffd98f9dd0b972033f6a35265867d30df0a4e
member_sha256: 404a34d900a2e61a7d4589fd368e0652dd127cb6e9255ea453c35a87f465787c
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HumanoidDescription.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# HumanoidDescription:SetEquippedEmotes — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HumanoidDescription.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#humanoiddescription) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
HumanoidDescription:SetEquippedEmotes(equippedEmotes: Array) -> ()
```

Sets the currently equipped emotes given an array of emote names.

**SetEquippedEmotes** sets the currently equipped emotes given an array of
emote names as they were passed to
[AddEmote](AddEmote%20-%20method.md) or
[SetEmotes](SetEmotes%20-%20method.md). It can also take an
array of tables similar to that returned by
[GetEquippedEmotes](GetEquippedEmotes%20-%20method.md). Calling
this function fires
[EquippedEmotesChanged](EquippedEmotesChanged%20-%20event.md).

#### Example

```lua
local hd = Instance.new("HumanoidDescription")
hd:SetEmotes({Salute = {3360689775}, Agree = {4849487550}})
-- Can provide either an array of strings... (index is slot number)
hd:SetEquippedEmotes({"Salute", "Agree"})
-- ...or an array of tables as returned by GetEquippedEmotes (Slot and Name keys set)
hd:SetEquippedEmotes({{Slot = 1, Name = "Salute"}, {Slot = 2, Name = "Agree"}})
```

See also:

- [HumanoidDescription System](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/characters/appearance.md),
  for more information on [HumanoidDescription](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HumanoidDescription.md).
- [GetEquippedEmotes](GetEquippedEmotes%20-%20method.md), which
  returns a value describing the equipped emotes set by this function
- [EquippedEmotesChanged](EquippedEmotesChanged%20-%20event.md),
  which fires when this function is called

### Parameters

**equippedEmotes** — `Array`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

An array of emote names. Example:

```lua
{ "Disagree", "Agree", "Salute" }
```

&ndash; OR &ndash; An array of tables describing the name and slot
which each emote is equipped. Example:

```lua
{
    {Slot = 3, Name = "Salute"},
    {Slot = 2, Name = "Agree"},
    {Slot = 1, Name = "Disagree"},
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HumanoidDescription.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/HumanoidDescription#SetEquippedEmotes) · [Exact member record](../../../Records/Members/2d399518e319da4c86b4.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
