---
title: ExperienceNotificationService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ExperienceNotificationService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ExperienceNotificationService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ExperienceNotificationService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ExperienceNotificationService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Service containing methods to validate users and prompt them to enable
experience notifications.


[Experience notifications](../../../production/promotion/experience-notifications.md)
are a way for 13+ users to keep up with their favorite experiences through
timely, personalized notifications. This service contains methods to validate
users and prompt them to enable notifications.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Instances

## Methods

### ExperienceNotificationService:CanPromptOptInAsync

Indicates whether the local player can be prompted to enable
notifications.


[CanPromptOptInAsync()](ExperienceNotificationService.md)
returns `true` if the local player can be prompted to enable
notifications. You should always use the result of this method before
calling [PromptOptIn()](ExperienceNotificationService.md)
since the ability to be prompted depends on various factors like the
player's age or whether they've already enabled notifications for your
experience.

This method always infers the **local** player
([Players.LocalPlayer](https://create.roblox.com/docs/reference/engine/classes/Players.md%29) and it can only be called from a
[LocalScript](LocalScript.md) or from a [Script](Script.md) with
[RunContext](BaseScript.md) set to
[Client](../enums/RunContext.md). It should also be called in a
`pcall()` since it's an asynchronous network call
that may occasionally fail.

See
[Experience notifications](../../../production/promotion/experience-notifications.md)
for more details on implementing and customizing notifications, using
launch data, and more.


**Code Samples:** ["ExperienceNotificationService1"]

**Returns**

- result (`boolean`): Whether the local player can be prompted to enable notifications.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Players", "Social"]

### ExperienceNotificationService:PromptOptIn

Shows an in-experience prompt for the local player to enable
notifications.


[PromptOptIn()](ExperienceNotificationService.md) prompts
the local player to enable notifications through an in-experience modal.
You should always use the result of
[CanPromptOptInAsync()](ExperienceNotificationService.md)
before calling this method since the ability to be prompted depends on
various factors like the player's age or whether they've already enabled
notifications for your experience.

This method always infers the **local** player
([Players.LocalPlayer](https://create.roblox.com/docs/reference/engine/classes/Players.md%29) and it can only be called from a
[LocalScript](LocalScript.md) or from a [Script](Script.md) with
[RunContext](BaseScript.md) set to
[Client](../enums/RunContext.md).

See
[Experience notifications](../../../production/promotion/experience-notifications.md)
for more details on implementing and customizing notifications, using
launch data, and more.


**Code Samples:** ["ExperienceNotificationService1"]

**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Players", "Social"]

## Events

### ExperienceNotificationService.OptInPromptClosed

Fires when the local player closes the prompt.


This event fires when the local player closes a prompt that was displayed
through [PromptOptIn()](ExperienceNotificationService.md).
It can only be connected in a [LocalScript](LocalScript.md) or in a [Script](Script.md)
with [RunContext](BaseScript.md) set to
[Client](../enums/RunContext.md).

See
[Experience notifications](../../../production/promotion/experience-notifications.md)
for more details on implementing and customizing notifications, using
launch data, and more.


**Code Samples:** ["ExperienceNotificationService1"]

**Security:** None

**Capabilities:** ["Players", "Social"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20D-F.md#experiencenotificationservice) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
