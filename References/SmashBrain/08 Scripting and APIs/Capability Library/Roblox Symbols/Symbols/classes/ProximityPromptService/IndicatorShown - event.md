---
title: ProximityPromptService.IndicatorShown — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ProximityPromptService/events/ProximityPromptService.IndicatorShown
owner: ProximityPromptService
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ProximityPromptService.yaml
source_sha256: 43eb99b9d0786a44c80c150af58b95480aab3dc6eb8d8fd8993065177528cfb0
member_sha256: 12dd754a3251602ee180ad829b7c4ede89cbf6df1986e415698b74424268f893
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ProximityPromptService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ProximityPromptService.IndicatorShown — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ProximityPromptService.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#proximitypromptservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["Service", "NotBrowsable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ProximityPromptService.IndicatorShown(prompt: ProximityPrompt)
```

Triggers client-side when a prompt's indicator becomes visible.

This event triggers client-side in connected local scripts when the
indicator for a [ProximityPrompt](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ProximityPrompt.md) becomes visible, which happens
when the player moves within the prompt's
[MaxIndicatorDistance](../ProximityPrompt/MaxIndicatorDistance%20-%20property.md) but
remains outside its
[MaxActivationDistance](../ProximityPrompt/MaxActivationDistance%20-%20property.md).
Indicators are opt-in: a prompt only shows one when its
[MaxIndicatorDistance](../ProximityPrompt/MaxIndicatorDistance%20-%20property.md) is set
greater than `0` (the default of `0` disables the indicator). Listening on
the service rather than on each [ProximityPrompt](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ProximityPrompt.md) is convenient when
implementing custom indicator UI globally.

### Parameters

**prompt** — `ProximityPrompt` — [ProximityPrompt](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ProximityPrompt.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The prompt whose indicator becomes visible.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ProximityPromptService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ProximityPromptService#IndicatorShown) · [Exact member record](../../../Records/Members/2b73e6025b5078001cd4.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
