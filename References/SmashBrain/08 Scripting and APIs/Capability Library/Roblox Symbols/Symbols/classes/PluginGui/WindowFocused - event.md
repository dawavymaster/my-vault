---
title: PluginGui.WindowFocused — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/PluginGui/events/PluginGui.WindowFocused
owner: PluginGui
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/PluginGui.yaml
source_sha256: 815948b74a97079822edb1f6d386c60363a18913b6c39d8bdcbdc69e883cc9d3
member_sha256: 40b6a250ef073753b77dd545bb1cee8500d0e93051502fe3dc1a2cb32244ff53
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginGui.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# PluginGui.WindowFocused — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PluginGui.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#plugingui) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [LayerCollector](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LayerCollector.md).

### Declaration

```text
PluginGui.WindowFocused()
```

Fires when the user begins interacting with the window of the PluginGui.

**WindowFocused** fires immediately when the user starts interacting with
the PluginGui's window, usually by clicking on it. This functions works
similarly to the similarly-named [UserInputService.WindowFocused](../UserInputService/WindowFocused%20-%20event.md)
event. It fires before any [GuiObject.InputBegan](../GuiObject/InputBegan%20-%20event.md) events related to
mouse buttons.

If another [PluginGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PluginGui.md) is in focus and the user focuses this
PluginGui, then this event fires after the other's
[WindowFocusReleased](WindowFocusReleased%20-%20event.md) event. However,
if the main game window was in focus, this event fires **after**
[UserInputService.WindowFocusReleased](../UserInputService/WindowFocusReleased%20-%20event.md).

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginGui.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/PluginGui#WindowFocused) · [Exact member record](../../../Records/Members/13857c5fa22a136e2740.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
