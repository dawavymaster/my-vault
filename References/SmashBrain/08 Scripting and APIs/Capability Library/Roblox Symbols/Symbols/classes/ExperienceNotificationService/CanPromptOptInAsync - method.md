---
title: ExperienceNotificationService:CanPromptOptInAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ExperienceNotificationService/methods/ExperienceNotificationService:CanPromptOptInAsync
owner: ExperienceNotificationService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ExperienceNotificationService.yaml
source_sha256: a11540673940dd519f5f1b19b3568aabcaabc85b2a8e82d1e96b2b710a8c97f9
member_sha256: cb439052679f6bfd7704f2cc3b25716ee5ebb78a5adde92f6e9d08cc2be0e808
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ExperienceNotificationService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ExperienceNotificationService:CanPromptOptInAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ExperienceNotificationService.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#experiencenotificationservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ExperienceNotificationService:CanPromptOptInAsync() -> boolean
```

Indicates whether the local player can be prompted to enable
notifications.

[CanPromptOptInAsync()](CanPromptOptInAsync%20-%20method.md)
returns `true` if the local player can be prompted to enable
notifications. You should always use the result of this method before
calling [PromptOptIn()](PromptOptIn%20-%20method.md)
since the ability to be prompted depends on various factors like the
player's age or whether they've already enabled notifications for your
experience.

This method always infers the **local** player
([Players.LocalPlayer](../Players/LocalPlayer%20-%20property.md)) and it can only be called from a
[LocalScript](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalScript.md) or from a [Script](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Script.md) with
[RunContext](../BaseScript/RunContext%20-%20property.md) set to
[Client](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RunContext.md). It should also be called in a
[pcall()](../../globals/Luau%20globals/pcall%20-%20function.md) since it's an asynchronous network call
that may occasionally fail.

See
[Experience notifications](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/production/promotion/experience-notifications.md)
for more details on implementing and customizing notifications, using
launch data, and more.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `boolean`

Whether the local player can be prompted to enable notifications.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ExperienceNotificationService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ExperienceNotificationService#CanPromptOptInAsync) · [Exact member record](../../../Records/Members/03e237f8ac45a48b8c62.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
