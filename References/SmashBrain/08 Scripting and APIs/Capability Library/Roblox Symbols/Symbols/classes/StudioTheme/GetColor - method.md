---
title: StudioTheme:GetColor — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/StudioTheme/methods/StudioTheme:GetColor
owner: StudioTheme
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/StudioTheme.yaml
source_sha256: 8caffe4c84129f3855cd3a484d18601b6faab8fc83bf18746c01df84ffda1fe7
member_sha256: 618a9fd67c52b020342696c2e2e507a22632571a3c2b69929c6bdfa06044c931
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StudioTheme.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# StudioTheme:GetColor — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StudioTheme.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#studiotheme) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
StudioTheme:GetColor(styleguideitem: StudioStyleGuideColor, modifier: StudioStyleGuideModifier = Default) -> Color3
```

Returns the color corresponding to the arguments provided.

The **GetColor()** function returns the [Color3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Color3.md) corresponding to
the arguments provided. For instance, if you would like to get the
[Color3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Color3.md) of the Studio "MainButton" when it's **disabled**, you
can use the following code:

```lua
settings().Studio.Theme:GetColor(Enum.StudioStyleGuideColor.MainButton, Enum.StudioStyleGuideModifier.Disabled)
```

See the [StudioStyleGuideColor](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/StudioStyleGuideColor.md) reference for a list of Studio
elements and [StudioStyleGuideModifier](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/StudioStyleGuideModifier.md) for a list of modifiers.

### Parameters

**styleguideitem** — `StudioStyleGuideColor` — [StudioStyleGuideColor](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/StudioStyleGuideColor.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The element you want to get the theme color for.

**modifier** — `StudioStyleGuideModifier` — [StudioStyleGuideModifier](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/StudioStyleGuideModifier.md)

Default field: `"Default"`.

The modifier you want to place on the `StyleGuideColor` element.

### Returns

**Result 1** — `Color3` — [Color3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Color3.md)

The corresponding Color3 theme value.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "PluginSecurity",
  "thread_safety": "Unsafe",
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StudioTheme.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/StudioTheme#GetColor) · [Exact member record](../../../Records/Members/49a8f858176ed97b25e7.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
