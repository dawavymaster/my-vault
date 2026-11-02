---
title: BaseScript.RunContext — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/BaseScript/properties/BaseScript.RunContext
owner: BaseScript
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/BaseScript.yaml
source_sha256: a719d42e0a848de8a7766aef52d1de3e1929abe10c96e87b822c06915e7af59a
member_sha256: 1571f1126463bf4b1039463920f9cd3d8ff001d94bb2a231237fc08c160a32e4
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BaseScript.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# BaseScript.RunContext — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BaseScript.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#basescript) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [LuaSourceContainer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LuaSourceContainer.md).

### Declaration

```text
BaseScript.RunContext: RunContext
```

Determines the context under which the script runs.

Determines the context under which the script runs. Only available for
[Scripts](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Script.md), not [LocalScripts](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalScript.md).

When set to `Legacy`, [Scripts](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Script.md) only run when parented to
certain containers. See
[Script types and locations](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/scripting/locations.md).

If `RunContext` is assigned while the script is running, the engine drops
its references to that thread, and a fresh run of the script is started
under the new context (if possible). A thread that is actively executing
continues to run until it next yields or returns.

**Type:** `RunContext` — [RunContext](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RunContext.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Behavior",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BaseScript.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/BaseScript#RunContext) · [Exact member record](../../../Records/Members/d95e5e8ed28dc7882063.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
