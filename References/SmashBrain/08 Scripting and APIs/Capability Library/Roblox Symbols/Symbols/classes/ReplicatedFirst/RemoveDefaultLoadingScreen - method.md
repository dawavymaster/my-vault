---
title: ReplicatedFirst:RemoveDefaultLoadingScreen — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ReplicatedFirst/methods/ReplicatedFirst:RemoveDefaultLoadingScreen
owner: ReplicatedFirst
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ReplicatedFirst.yaml
source_sha256: 1aa89c16cca3d4270eabd00d838fa217d6a90dcb68a1e7587a2aa747587c910b
member_sha256: a2a359e7d38d2440aea5460fd062ad16b636f594752187bc41baf9d04dd45930
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ReplicatedFirst.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ReplicatedFirst:RemoveDefaultLoadingScreen — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ReplicatedFirst.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#replicatedfirst) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ReplicatedFirst:RemoveDefaultLoadingScreen() -> ()
```

Immediately removes the default Roblox loading screen.

Immediately removes the default Roblox loading screen. Note that if any
object has been placed in `ReplicatedFirst`, the default loading screen
will be removed after a few seconds regardless if this method has been
called or not.

You should **not** remove the default loading screen unless you want to
display your own. If you remove the default screen without a replacement,
players will be able to see geometry loading in the background.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ReplicatedFirst.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ReplicatedFirst#RemoveDefaultLoadingScreen) · [Exact member record](../../../Records/Members/8fad521c0d460805540b.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
