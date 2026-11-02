---
title: ProximityPromptService.PromptShown — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ProximityPromptService/events/ProximityPromptService.PromptShown
owner: ProximityPromptService
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ProximityPromptService.yaml
source_sha256: 43eb99b9d0786a44c80c150af58b95480aab3dc6eb8d8fd8993065177528cfb0
member_sha256: da928f1db19d9e27eb9a3a5c07fc79c6f64bc42f483c77c9850ba4d2239939bd
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ProximityPromptService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ProximityPromptService.PromptShown — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ProximityPromptService.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#proximitypromptservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["Service", "NotBrowsable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ProximityPromptService.PromptShown(prompt: ProximityPrompt, inputType: ProximityPromptInputType)
```

Triggers client-side when a prompt becomes visible.

This event triggers client-side in connected local scripts when a prompt
becomes visible.

### Parameters

**prompt** — `ProximityPrompt` — [ProximityPrompt](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ProximityPrompt.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The prompt instance that becomes visible.

**inputType** — `ProximityPromptInputType` — [ProximityPromptInputType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ProximityPromptInputType.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The input that triggered the event.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ProximityPromptService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ProximityPromptService#PromptShown) · [Exact member record](../../../Records/Members/97abd030c0fad4a2c9b0.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
