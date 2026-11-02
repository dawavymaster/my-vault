---
title: ExperienceNotificationService.OptInPromptClosed — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ExperienceNotificationService/events/ExperienceNotificationService.OptInPromptClosed
owner: ExperienceNotificationService
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ExperienceNotificationService.yaml
source_sha256: a11540673940dd519f5f1b19b3568aabcaabc85b2a8e82d1e96b2b710a8c97f9
member_sha256: 41e9d1387c4313eb937856d9cebd4e1ebaacf4d4c948e3631a858f3eea64d18b
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ExperienceNotificationService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ExperienceNotificationService.OptInPromptClosed — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ExperienceNotificationService.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#experiencenotificationservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ExperienceNotificationService.OptInPromptClosed()
```

Fires when the local player closes the prompt.

This event fires when the local player closes a prompt that was displayed
through [PromptOptIn()](PromptOptIn%20-%20method.md).
It can only be connected in a [LocalScript](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalScript.md) or in a [Script](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Script.md)
with [RunContext](../BaseScript/RunContext%20-%20property.md) set to
[Client](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RunContext.md).

See
[Experience notifications](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/production/promotion/experience-notifications.md)
for more details on implementing and customizing notifications, using
launch data, and more.

### Parameters

The upstream declaration lists no parameters.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "capabilities": [
    "Players",
    "Social"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "ExperienceNotificationService1"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ExperienceNotificationService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ExperienceNotificationService#OptInPromptClosed) · [Exact member record](../../../Records/Members/9e8a2fa7567b2e759962.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
