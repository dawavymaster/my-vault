---
title: PluginMenu:ShowAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/PluginMenu/methods/PluginMenu:ShowAsync
owner: PluginMenu
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/PluginMenu.yaml
source_sha256: 8242c8bdeccda0fac194c6ba18ecc192a73b93a25c525f5b7d71f18a24d4eb0c
member_sha256: e996d6ff044f47e17e2e6c1962c4c2fa4db86aadcd0e265d58ff60046f581851
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginMenu.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# PluginMenu:ShowAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PluginMenu.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#pluginmenu) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
PluginMenu:ShowAsync() -> Instance
```

Shows the menu at the mouse cursor. Yields until either an item is
selected or the menu is closed.

Shows the menu at the mouse cursor. It yields until either an item is
selected or the menu is closed. The selected action fires its
[PluginAction.Triggered](../PluginAction/Triggered%20-%20event.md) event.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `Instance`

The [PluginAction](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PluginAction.md) item that was selected or `nil`.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields"
  ],
  "security": "PluginSecurity",
  "thread_safety": "Unsafe",
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginMenu.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/PluginMenu#ShowAsync) · [Exact member record](../../../Records/Members/da2987d0acb411886783.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
