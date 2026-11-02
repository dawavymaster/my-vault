---
title: RunService.Rollback — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/RunService/events/RunService.Rollback
owner: RunService
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/RunService.yaml
source_sha256: b522390159a1a4f16b748fd5db7c7d0d14973256d08ab3e26a4134f3d6d54adb
member_sha256: e22b3ee3c472439889416218f21be1a7cf1500b2f02e58f944bc833307231d29
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RunService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# RunService.Rollback — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/RunService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#runservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
RunService.Rollback(time: double)
```

In the server authority model, this fires after rolling back the predicted
state due to a misprediction, but before resimulation begins.

When server authority is enabled, the `Rollback` event fires after the
engine detects a misprediction and rolls back all eligible state
(properties, attributes, and related physics and animation state), but
before the engine resimulates the rolled-back steps.

Use this event to update state in your place that wouldn't otherwise be
rolled back after a misprediction. For example, if you maintain gameplay
state that can't be stored in a property or attribute with simulation
access, you can listen for this event, compare the rolled-back-to step
against your farthest-reached step, and rewind your custom state
accordingly.

### Parameters

**time** — `double`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The time (in seconds) that we are rolling back to.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "capabilities": [
    "Basic"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "RunService-Rollback"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RunService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/RunService#Rollback) · [Exact member record](../../../Records/Members/4e3381790d69011364c0.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
