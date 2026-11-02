---
title: ProximityPromptService.PromptButtonHoldBegan — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ProximityPromptService/events/ProximityPromptService.PromptButtonHoldBegan
owner: ProximityPromptService
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ProximityPromptService.yaml
source_sha256: 43eb99b9d0786a44c80c150af58b95480aab3dc6eb8d8fd8993065177528cfb0
member_sha256: 1bea1c85e28063b810e2f5e53f414ec86f00bc0fdd6b3d2dcd3c1f3c65379822
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ProximityPromptService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ProximityPromptService.PromptButtonHoldBegan — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ProximityPromptService.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#proximitypromptservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["Service", "NotBrowsable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ProximityPromptService.PromptButtonHoldBegan(prompt: ProximityPrompt, playerWhoTriggered: Player)
```

Triggers when the player begins holding down the
[KeyboardKeyCode](../ProximityPrompt/KeyboardKeyCode%20-%20property.md) key/button on a
prompt with a non-zero [HoldDuration](../ProximityPrompt/HoldDuration%20-%20property.md).

This event triggers when the player begins holding down the
[KeyboardKeyCode](../ProximityPrompt/KeyboardKeyCode%20-%20property.md) key/button on a
prompt with a non-zero [HoldDuration](../ProximityPrompt/HoldDuration%20-%20property.md).

### Parameters

**prompt** — `ProximityPrompt` — [ProximityPrompt](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ProximityPrompt.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The prompt that the player begins interacting with.

**playerWhoTriggered** — `Player` — [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The player who holds the key/button.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "capabilities": [
    "Input"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ProximityPromptService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ProximityPromptService#PromptButtonHoldBegan) · [Exact member record](../../../Records/Members/86c2d27c608665a0771a.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
