---
title: PluginGui.WindowFocusReleased — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/PluginGui/events/PluginGui.WindowFocusReleased
owner: PluginGui
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/PluginGui.yaml
source_sha256: 815948b74a97079822edb1f6d386c60363a18913b6c39d8bdcbdc69e883cc9d3
member_sha256: 5479649334cf3b6f3aeaa01ea870b9b82f29901287901ad2fd760d3fc064f641
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginGui.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# PluginGui.WindowFocusReleased — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PluginGui.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#plugingui) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [LayerCollector](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LayerCollector.md).

### Declaration

```text
PluginGui.WindowFocusReleased()
```

Fires when the user stops interacting with the window of the PluginGui.

**WindowFocusReleased** fires immediately when the user stops interacting
with the PluginGui's window, usually by clicking on something not in the
window. This functions works similarly to the similarly-named
[UserInputService.WindowFocusReleased](../UserInputService/WindowFocusReleased%20-%20event.md) event.

If focus is moving to another [PluginGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PluginGui.md) while the user had this
PluginGui in focus, then this event fires before the other's
[WindowFocused](WindowFocused%20-%20event.md) event. However, if the main
game window is being put in focus, this event fires **after**
[UserInputService.WindowFocused](../UserInputService/WindowFocused%20-%20event.md).

### Parameters

The upstream declaration lists no parameters.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "PluginSecurity",
  "capabilities": [
    "UI"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "plugingui-focus"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginGui.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/PluginGui#WindowFocusReleased) · [Exact member record](../../../Records/Members/21b5988c6e5f2e46667d.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
