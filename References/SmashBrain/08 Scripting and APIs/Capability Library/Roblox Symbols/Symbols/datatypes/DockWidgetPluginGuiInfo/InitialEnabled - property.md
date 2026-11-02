---
title: DockWidgetPluginGuiInfo.InitialEnabled — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/DockWidgetPluginGuiInfo/properties/DockWidgetPluginGuiInfo.InitialEnabled
owner: DockWidgetPluginGuiInfo
namespace: datatypes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/DockWidgetPluginGuiInfo.yaml
source_sha256: d3e5ed9faa1f5f66bbf636b643b5185e6f3190189182b064fb277a3a5a1fbdd5
member_sha256: 2c91a5f2dd81286bf332137512fd1db748b9eb7ec7e22c4dc0fe1fe73b3946b4
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/DockWidgetPluginGuiInfo.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# DockWidgetPluginGuiInfo.InitialEnabled — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/DockWidgetPluginGuiInfo.md) · [Owner symbol route](../../../Routes/Datatypes.md#dockwidgetpluginguiinfo) · [Symbol home](../../../INDEX.md)

### Declaration

```text
DockWidgetPluginGuiInfo.InitialEnabled: bool
```

The enabled state of the [PluginGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PluginGui.md) if it does not have a saved
state from a previous session.

The initial enabled state of a [PluginGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PluginGui.md) created using this
[DockWidgetPluginGuiInfo](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/DockWidgetPluginGuiInfo.md). If a [PluginGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PluginGui.md) with the same
''pluginGuiId'' has previously been created in an earlier session of
Roblox Studio, then it will reload that saved enabled state (unless
`InitialEnabledShouldOverrideRestore` is true).

**Type:** `bool`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "default": null,
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/DockWidgetPluginGuiInfo.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/DockWidgetPluginGuiInfo#InitialEnabled) · [Exact member record](../../../Records/Members/d20b1a38a397cc3688ef.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
