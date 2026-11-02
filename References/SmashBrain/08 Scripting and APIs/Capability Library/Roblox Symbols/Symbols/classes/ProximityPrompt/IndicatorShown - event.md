---
title: ProximityPrompt.IndicatorShown — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ProximityPrompt/events/ProximityPrompt.IndicatorShown
owner: ProximityPrompt
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ProximityPrompt.yaml
source_sha256: 09c62ad4ba5cb22a8e8bbf23d6bc4e632a0a4221652e52d1a025788c46208fe0
member_sha256: 612f98643228e83ceb48193b6ffca1b3f10f4e712b170faca6702aba12c59cb9
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ProximityPrompt.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ProximityPrompt.IndicatorShown — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ProximityPrompt.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#proximityprompt) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ProximityPrompt.IndicatorShown()
```

Fires on the client when a lightweight indicator for the prompt becomes
visible.

Fires client-side when a lightweight indicator for this
[ProximityPrompt](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ProximityPrompt.md) becomes visible, which occurs when the player's
[character](../Player/Character%20-%20property.md) is within
[ProximityPrompt.MaxIndicatorDistance](MaxIndicatorDistance%20-%20property.md) of the prompt but still
farther away than [ProximityPrompt.MaxActivationDistance](MaxActivationDistance%20-%20property.md). Listen to
this event to render a custom indicator UI.

Because [ProximityPrompt.MaxIndicatorDistance](MaxIndicatorDistance%20-%20property.md) defaults to `0`,
indicators are disabled unless you set it to a value greater than `0`.

### Parameters

The upstream declaration lists no parameters.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "capabilities": [
    "UI",
    "Input"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ProximityPrompt.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt#IndicatorShown) · [Exact member record](../../../Records/Members/08997524e441d4c6e431.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
