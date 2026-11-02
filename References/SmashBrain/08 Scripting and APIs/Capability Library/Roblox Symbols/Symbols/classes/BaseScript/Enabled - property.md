---
title: BaseScript.Enabled — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/BaseScript/properties/BaseScript.Enabled
owner: BaseScript
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/BaseScript.yaml
source_sha256: a719d42e0a848de8a7766aef52d1de3e1929abe10c96e87b822c06915e7af59a
member_sha256: bedb72e6e2736014ad85464c8e9531b49549e6bd453d126f3e62afa3adc7059f
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BaseScript.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# BaseScript.Enabled — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BaseScript.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#basescript) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [LuaSourceContainer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LuaSourceContainer.md).

### Declaration

```text
BaseScript.Enabled: boolean
```

Determines whether a [BaseScript](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BaseScript.md) runs or not.

Determines whether a [BaseScript](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BaseScript.md) runs or not. We recommend this
property over the similar but opposite
[Disabled](Disabled%20-%20property.md).

Setting this property to false while the script is running drops its
references to the script's thread; a thread that is yielded (or that
yields later) is never resumed and becomes eligible for garbage
collection. A thread that is actively executing continues to run until it
next yields or returns.

If this property is changed from false to true, a fresh run of the script
is started. This means that [Enabled](Enabled%20-%20property.md) can be
toggled to restart a script.

**Type:** `boolean`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "NotReplicated"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Behavior",
  "serialization": {
    "can_load": false,
    "can_save": false
  },
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BaseScript.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/BaseScript#Enabled) · [Exact member record](../../../Records/Members/2210070939404dcf2cca.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
