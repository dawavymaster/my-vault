---
title: SocialService:GetUpcomingExperienceEventsAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/SocialService/methods/SocialService:GetUpcomingExperienceEventsAsync
owner: SocialService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/SocialService.yaml
source_sha256: 574cd9b785d9d91e8688c0b7828cefe24475dc74083c43147d5b81b8284554a6
member_sha256: 2e0fe8990be15c472e3d6a5193e6f663585e1ddcd068863e631db9204931f884
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SocialService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# SocialService:GetUpcomingExperienceEventsAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SocialService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#socialservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
SocialService:GetUpcomingExperienceEventsAsync() -> List<ExperienceEvent>
```

Returns active and upcoming experience events for the current experience.

`GetUpcomingExperienceEventsAsync()` yields while the client requests data
for the current experience and then returns an array of dictionaries, each
with the same structure described in
[GetExperienceEventAsync()](GetExperienceEventAsync%20-%20method.md).
The array includes only events that are currently active or have not yet
ended, excluding cancelled, moderated, or unpublished events. Results are
sorted so the soonest start time appears first.

Use this method to discover valid event IDs at runtime rather than
hardcoding them; hardcoded IDs become stale when events end and cause RSVP
prompts to fail until the experience is republished.

If the service indicates there are no matching events, this method returns
an empty array. Requests may raise a `HttpError <status>` message if the
service returns an unexpected error code.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `List<ExperienceEvent>`

An array of dictionaries describing each active or upcoming event in
the current experience, ordered by soonest start time first.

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
    "Social"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "SocialService-GetUpcomingExperienceEventsAsync"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SocialService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/SocialService#GetUpcomingExperienceEventsAsync) · [Exact member record](../../../Records/Members/f71abf28e01f7677c5f6.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
