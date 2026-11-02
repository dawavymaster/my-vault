---
title: 'MDN — SourceBuffer: appendWindowStart property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/appendWindowStart
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 00b089779d776be59f874b8ebca5ebb61aa8a514b0783b67a5a89aa97d476c55
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 154
---

# MDN — SourceBuffer: appendWindowStart property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [MediaSource](Web-API-MediaSource--4eaee48aa6.md) · [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/appendWindowStart) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/sourcebuffer/appendwindowstart/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/sourcebuffer/appendwindowstart/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.SourceBuffer.appendWindowStart`

## Reference text

*[worker availability: see upstream page]*

The **`appendWindowStart`** property of the
[SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md) interface controls the timestamp for the start of the [append window](https://w3c.github.io/media-source/#append-window), a
timestamp range that can be used to filter what media data is appended to the
`SourceBuffer`. Coded media frames with timestamps within this range will be
appended, whereas those outside the range will be filtered out.

The default value of `appendWindowStart` is the presentation start time,
which is the beginning time of the playable media.

## Value

A double, indicating the start time of the append window, in seconds.

### Exceptions

The following exceptions may be thrown when setting a new value for this property:

- `InvalidAccessError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if an attempt was made to set the value to less than 0 or to a value greater
    than or equal to
    [SourceBuffer.appendWindowEnd](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/appendWindowEnd).
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if this [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md) object is being updated (i.e.,
    its [SourceBuffer.updating](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/updating) property is
    currently `true`), or this `SourceBuffer` has been
    removed from the [MediaSource](Web-API-MediaSource--4eaee48aa6.md).

## Examples

TBD

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/appendWindowStart)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/appendWindowStart)

## See also

- [MediaSource](Web-API-MediaSource--4eaee48aa6.md)
- [SourceBufferList](https://developer.mozilla.org/en-US/docs/Web/API/SourceBufferList)
