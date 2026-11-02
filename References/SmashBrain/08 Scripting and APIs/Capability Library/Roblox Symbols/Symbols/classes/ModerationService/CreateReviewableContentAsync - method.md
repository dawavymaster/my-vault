---
title: ModerationService:CreateReviewableContentAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ModerationService/methods/ModerationService:CreateReviewableContentAsync
owner: ModerationService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ModerationService.yaml
source_sha256: 5e3fd04f440176f3cb8ac899c585e24bc6313f6947433a8745c37f1c8b6918e8
member_sha256: 1e6011e5628055e4bf5c42f4eb3b8ab5dfa9c8b07cbea3e5657f1006977801e0
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ModerationService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ModerationService:CreateReviewableContentAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ModerationService.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#moderationservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ModerationService:CreateReviewableContentAsync(config: Dictionary) -> string
```

Registers user-generated captures for moderation review and triggers the
owning clients to upload them, returning the reviewable-content ID.

Registers one or more captures as a single unit of reviewable content and
starts its moderation review. This is a yielding function that must be
called on the server and is restricted to allow-listed universes; calling
it from a universe that is not permitted to use this API raises an error.

The `config` table accepts:

- `Id` — An optional caller-chosen ID for the reviewable content.
  Supplying an ID that already exists raises an error.
- `Ref` — An optional reference string echoed back on the events delivered
  to processors bound with
  [BindReviewableContentEventProcessor()](BindReviewableContentEventProcessor%20-%20method.md).
- `Content` — A list of items (currently limited to one), each containing
  either an `Image` or a `Video` table with a `UserId` (the owning player)
  and a `ContentKey` obtained from
  [CreateReviewableContentKey()](CreateReviewableContentKey%20-%20method.md).

The method registers the content with the backend and returns the
reviewable content ID. Review results are later delivered to bound
processors as the moderation review completes.

### Parameters

**config** — `Dictionary`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A table of parameters describing the content to review, including an
optional `Id`, an optional `Ref`, and a `Content` list of image or
video items.

### Returns

**Result 1** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

The ID of the created reviewable content.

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
    "Consequences"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ModerationService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ModerationService#CreateReviewableContentAsync) · [Exact member record](../../../Records/Members/d2c7b5d696583bcf0b09.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
