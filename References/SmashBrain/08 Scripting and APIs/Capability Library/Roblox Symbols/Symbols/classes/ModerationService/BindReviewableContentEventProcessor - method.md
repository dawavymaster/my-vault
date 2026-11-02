---
title: ModerationService:BindReviewableContentEventProcessor — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ModerationService/methods/ModerationService:BindReviewableContentEventProcessor
owner: ModerationService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ModerationService.yaml
source_sha256: 5e3fd04f440176f3cb8ac899c585e24bc6313f6947433a8745c37f1c8b6918e8
member_sha256: 306048d9cd5baeb6864b6ef999bf9ef75cd43af0978f0178fe2be5574b665a9b
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ModerationService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ModerationService:BindReviewableContentEventProcessor — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ModerationService.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#moderationservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ModerationService:BindReviewableContentEventProcessor(priority: int, callback: Function) -> RBXScriptConnection
```

Registers a server-side processor, ordered by `priority`, that is invoked
for each moderation review event on reviewable content.

Binds a callback that the server invokes for each moderation review event
produced for content registered through
[CreateReviewableContentAsync()](CreateReviewableContentAsync%20-%20method.md).

Once at least one processor is bound, review events are delivered to the
bound processors in `priority` order. The `callback` function receives a
single table with the following fields:

- `Id` — The reviewable-content ID the event refers to.
- `State` — The review state (`ReviewableContentState`).
- `Ref` — The optional caller-supplied reference string passed to
  [CreateReviewableContentAsync()](CreateReviewableContentAsync%20-%20method.md),
  present only when one was supplied.
- `ModerationResult` — Present when a moderation result is available, a
  table with a `Category` (`ModerationResultCategory`) and, when a
  violation is detected, a `Labels` array of `ModerationResultLabel`
  values.

Processors run as a chain: if a processor returns `true`, the event is
acknowledged, deleted from the backend, and removed from the pending set,
and no further processors run for that event. If it returns `false` (or
does not return a boolean), the next processor runs; if no processor
returns `true`, the event is left unacknowledged and redelivered on a
later poll.

### Parameters

**priority** — `int`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Determines the order in which this processor is invoked relative to
other bound processors.

**callback** — `Function`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The function invoked for each reviewable-content event. It receives a
table describing the event and should return `true` to acknowledge the
event or `false` to leave it for redelivery.

### Returns

**Result 1** — `RBXScriptConnection` — [RBXScriptConnection](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RBXScriptConnection.md)

A connection that can be disconnected to unregister the processor.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Consequences"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ModerationService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ModerationService#BindReviewableContentEventProcessor) · [Exact member record](../../../Records/Members/608b8a5ea73f367bb5f8.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
