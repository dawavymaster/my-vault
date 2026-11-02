---
title: ModerationService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ModerationService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ModerationService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ModerationService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ModerationService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Server-side service for submitting player captures to content moderation
review and receiving the results asynchronously.


`ModerationService` lets server-side experience code submit user-generated
captures (screenshots taken with [CaptureService:CaptureScreenshot()](CaptureService.md)
and videos recorded with [CaptureService:StartVideoCaptureAsync()](https://create.roblox.com/docs/reference/engine/classes/CaptureService.md%29) to
Roblox's content moderation pipeline and receive the review results
asynchronously.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Instances

## Methods

### ModerationService:BindReviewableContentEventProcessor

Registers a server-side processor, ordered by `priority`, that is invoked
for each moderation review event on reviewable content.


Binds a callback that the server invokes for each moderation review event
produced for content registered through
[CreateReviewableContentAsync()](ModerationService.md).

Once at least one processor is bound, review events are delivered to the
bound processors in `priority` order. The `callback` function receives a
single table with the following fields:

- `Id` — The reviewable-content ID the event refers to.
- `State` — The review state (`ReviewableContentState`).
- `Ref` — The optional caller-supplied reference string passed to
  [CreateReviewableContentAsync()](ModerationService.md),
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


**Parameters**

- priority (`int`): Determines the order in which this processor is invoked relative to
other bound processors.


- callback (`Function`): The function invoked for each reviewable-content event. It receives a
table describing the event and should return `true` to acknowledge the
event or `false` to leave it for redelivery.


**Returns**

- result (`RBXScriptConnection`): A connection that can be disconnected to unregister the processor.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Consequences"]

### ModerationService:CreateReviewableContentAsync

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
  [BindReviewableContentEventProcessor()](ModerationService.md).
- `Content` — A list of items (currently limited to one), each containing
  either an `Image` or a `Video` table with a `UserId` (the owning player)
  and a `ContentKey` obtained from
  [CreateReviewableContentKey()](ModerationService.md).

The method registers the content with the backend and returns the
reviewable content ID. Review results are later delivered to bound
processors as the moderation review completes.


**Parameters**

- config (`Dictionary`): A table of parameters describing the content to review, including an
optional `Id`, an optional `Ref`, and a `Content` list of image or
video items.


**Returns**

- result (`string`): The ID of the created reviewable content.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Consequences"]

### ModerationService:CreateReviewableContentKey

Returns an opaque key that identifies a screenshot or video capture for
use with
[CreateReviewableContentAsync()](ModerationService.md).


Produces an opaque key that describes a single capture so it can be
submitted to
[CreateReviewableContentAsync()](ModerationService.md).

The `content` must reference a supported capture (a temporary content URI
produced by [CaptureService:CaptureScreenshot()](CaptureService.md), a
[ScreenshotCapture](ScreenshotCapture.md) object, or a [VideoCapture](VideoCapture.md) object). Any
other content raises an error.


**Parameters**

- content (`Content`): A [Content](../datatypes/Content.md) referring to a screenshot or video capture (a
temporary URI from [CaptureService:CaptureScreenshot()](CaptureService.md), a
[ScreenshotCapture](ScreenshotCapture.md), or a [VideoCapture](https://create.roblox.com/docs/reference/engine/classes/VideoCapture.md%29).


**Returns**

- result (`string`): An opaque content key identifying the capture.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Consequences"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20J-M.md#moderationservice) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
