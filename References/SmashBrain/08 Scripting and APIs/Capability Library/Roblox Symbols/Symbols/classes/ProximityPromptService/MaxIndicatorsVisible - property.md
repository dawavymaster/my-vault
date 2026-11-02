---
title: ProximityPromptService.MaxIndicatorsVisible — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ProximityPromptService/properties/ProximityPromptService.MaxIndicatorsVisible
owner: ProximityPromptService
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ProximityPromptService.yaml
source_sha256: 43eb99b9d0786a44c80c150af58b95480aab3dc6eb8d8fd8993065177528cfb0
member_sha256: b4831a439ef8120a72b24417791cf3ff3ba0cd428ed8de33e72d341253c9f62f
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ProximityPromptService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ProximityPromptService.MaxIndicatorsVisible — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ProximityPromptService.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#proximitypromptservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["Service", "NotBrowsable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ProximityPromptService.MaxIndicatorsVisible: int
```

Maximum number of prompt indicators that can be visible at once.

This property sets the maximum number of prompt indicators that can be
visible at the same time. Indicators are lightweight distance hints shown
for [ProximityPrompts](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ProximityPrompt.md) when the player is within the
prompt's [MaxIndicatorDistance](../ProximityPrompt/MaxIndicatorDistance%20-%20property.md)
but still outside its
[MaxActivationDistance](../ProximityPrompt/MaxActivationDistance%20-%20property.md).

This property defaults to `16` and is clamped to the range `[0, 64]`.
Because indicators are opt-in per prompt — a prompt's
[MaxIndicatorDistance](../ProximityPrompt/MaxIndicatorDistance%20-%20property.md) defaults
to `0`, which disables its indicator — this property has no visible effect
unless at least one prompt sets a non-zero
[MaxIndicatorDistance](../ProximityPrompt/MaxIndicatorDistance%20-%20property.md).

**Type:** `int`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Input"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ProximityPromptService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ProximityPromptService#MaxIndicatorsVisible) · [Exact member record](../../../Records/Members/b5a15b3116dbe1afe402.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
