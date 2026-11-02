---
title: RunService.Misprediction — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/RunService/events/RunService.Misprediction
owner: RunService
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/RunService.yaml
source_sha256: b522390159a1a4f16b748fd5db7c7d0d14973256d08ab3e26a4134f3d6d54adb
member_sha256: a534730d11093ea697a4a44da10393be38fe0972d2c5663b48ad36980967377c
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RunService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# RunService.Misprediction — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/RunService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#runservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
RunService.Misprediction(time: double, instances: Array, stats: Dictionary)
```

In the server authority model, fires during prediction when the engine
detects that the client has diverged from the server's authoritative
state. Intended for plugin-based debugging.

With server authority enabled, the Misprediction event fires when a
received server state differs from the predicted state.

Use this event to build debugging tools that inspect misprediction data
programmatically. For example, a plugin could listen for this event and
track which instances are frequently mispredicting, what properties are
diverging, and by how much.

##### Instances Array

Each entry in the `instances` array is a table with the following
structure:

<table size="small">
  <thead>
    <tr>
      <th>Field</th>
      <th>Type</th>
      <th>Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>Instance</code></td>
      <td><code>Instance</code></td>
      <td>The instance that was mispredicted.</td>
    </tr>
    <tr>
      <td><code>Properties</code></td>
      <td><code>dictionary?</code></td>
      <td>Properties that were mispredicted. Each key is a property name
mapping to a table with the client's <code>Predicted</code> and
owner's/server's <code>Authoritative</code> values as captured on the
step when the client first mispredicted the owner's value. Only
present if there are property mismatches.</td>
    </tr>
    <tr>
      <td><code>Attributes</code></td>
      <td><code>dictionary?</code></td>
      <td>Attributes that were mispredicted. Each key is a property name
mapping to a table with the client's <code>Predicted</code> and
owner's/server's <code>Authoritative</code> values as captured on the
step when the client first mispredicted the owner's value. Only
present if there are attribute mismatches.</td>
    </tr>
  </tbody>
</table>

##### Stats Dictionary

The `stats` dictionary contains the following fields:

<table size="small">
  <thead>
    <tr>
      <th>Field</th>
      <th>Type</th>
      <th>Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>ResimulationTime</code></td>
      <td>number</td>
      <td>The time spent during resimulation (or the amount of time rolled
back).</td>
    </tr>
  </tbody>
</table>

##### Code Sample

### Parameters

**time** — `double`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The time (in seconds) from the start of simulation at which the
client's predicted state first diverged from the server's
authoritative state.

**instances** — `Array`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

An array of tables, each describing an [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md) that was
mispredicted. See below for the structure of each entry.

**stats** — `Dictionary`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A dictionary of statistics about the misprediction. See below for the
structure.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "capabilities": [
    "Basic",
    "PluginOrOpenCloud"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "RunService-Misprediction"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RunService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/RunService#Misprediction) · [Exact member record](../../../Records/Members/1cf39316c18351ba5e2d.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
