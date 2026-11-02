---
title: PluginGui:BindToClose — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/PluginGui/methods/PluginGui:BindToClose
owner: PluginGui
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/PluginGui.yaml
source_sha256: 815948b74a97079822edb1f6d386c60363a18913b6c39d8bdcbdc69e883cc9d3
member_sha256: 09d778ae0fc45470cd3a8e616e44f9d0a0cbe38be5dcd96d6541079157172676
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginGui.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# PluginGui:BindToClose — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PluginGui.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#plugingui) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [LayerCollector](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LayerCollector.md).

### Declaration

```text
PluginGui:BindToClose(function: Function = nil) -> ()
```

Binds a function that runs when the user closes the [PluginGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PluginGui.md).

This method binds a function that runs when the user clicks the close
button of the [PluginGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PluginGui.md). The widget closes and its
[Enabled](../LayerCollector/Enabled%20-%20property.md) property becomes `false` even when
a function is bound, so the function can't prevent or delay closing. Use
it to perform tasks such as saving work when the widget closes.

For example, the following code saves work when the user closes the
widget:

```lua
local function saveWork()
	-- Save the user's work here.
end

pluginGui:BindToClose(function()
	saveWork()
end)
```

Call `BindToClose()` without an argument to unbind the current function:

```lua
pluginGui:BindToClose()
```

See also:

- [Plugin:CreateDockWidgetPluginGuiAsync()](../Plugin/CreateDockWidgetPluginGuiAsync%20-%20method.md) to create a
  [PluginGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PluginGui.md)
- [DataModel:BindToClose()](../DataModel/BindToClose%20-%20method.md), which can be used to bind a function to
  the game ending and should not be confused with this function

### Parameters

**function** — `Function`

Default field: `"nil"`.

The function to bind the close button to. If no function is specified
then any previously specified function will be unbound.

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
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginGui.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/PluginGui#BindToClose) · [Exact member record](../../../Records/Members/5202d266e3b5a34b81ff.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
