---
title: ProximityPrompt.PromptButtonHoldEnded — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ProximityPrompt/events/ProximityPrompt.PromptButtonHoldEnded
owner: ProximityPrompt
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ProximityPrompt.yaml
source_sha256: 09c62ad4ba5cb22a8e8bbf23d6bc4e632a0a4221652e52d1a025788c46208fe0
member_sha256: b86ff3a89a7beb9547cb01a8ac1e7e6cd65f5a00e971d62b9141a269a69d5423
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ProximityPrompt.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ProximityPrompt.PromptButtonHoldEnded — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ProximityPrompt.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#proximityprompt) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ProximityPrompt.PromptButtonHoldEnded(playerWhoTriggered: Player)
```

Triggers when the player ends holding down the button on a prompt with a
non-zero [ProximityPrompt.HoldDuration](HoldDuration%20-%20property.md).

This event triggers when the player ends holding down the button on a
prompt with a non-zero [ProximityPrompt.HoldDuration](HoldDuration%20-%20property.md). One possible
usage includes to animate a hold progress bar.

### Parameters

**playerWhoTriggered** — `Player` — [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The player who ended the input hold.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ProximityPrompt.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt#PromptButtonHoldEnded) · [Exact member record](../../../Records/Members/0bad85b73e64e00ccd3e.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
