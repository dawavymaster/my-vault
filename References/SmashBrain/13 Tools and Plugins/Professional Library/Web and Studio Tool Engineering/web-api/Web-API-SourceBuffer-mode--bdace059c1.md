---
title: 'MDN — SourceBuffer: mode property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/mode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 92dfa0a970cd0924cb844025acfa5e6de86d9253fa9e3cb274a9d814ee9c2e6f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 306
---

# MDN — SourceBuffer: mode property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [MediaSource](Web-API-MediaSource--4eaee48aa6.md) · [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md) · [SourceBuffer: appendBuffer() method](Web-API-SourceBuffer-appendBuffer--ffac47b859.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/mode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/sourcebuffer/mode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/sourcebuffer/mode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.SourceBuffer.mode`

## Reference text

*[worker availability: see upstream page]*

The **`mode`** property of the [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md)
interface controls whether media segments can be appended to the
`SourceBuffer` in any order, or in a strict sequence.

The two available values are:

- `segments`: The media segment timestamps determine the order in which the
  segments are played. The segments can be appended to the `SourceBuffer` in
  any order.
- `sequence`: The order in which the segments are appended to the
  `SourceBuffer` determines the order in which they are played. Segment
  timestamps are generated automatically for the segments that observe this order.

The mode value is initially set when the `SourceBuffer` is created using
`MediaSource.addSourceBuffer()`. If timestamps already exist for the media
segments, then the value will be set to `segments`; if they don't, then the
value will be set to `sequence`.

If you try to set the `mode` property value to `segments` when
the initial value is `sequence`, an exception will be thrown. The existing
segment order must be maintained in `sequence` mode. You can, however, change
the value from `segments` to `sequence`. It just means the play
order will be fixed, and new timestamps generated to reflect this.

This property cannot be changed during while the `SourceBuffer` is
processing either an [appendBuffer()](Web-API-SourceBuffer-appendBuffer--ffac47b859.md) or
[remove()](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/remove) call.

## Value

A string.

### Exceptions

The following exceptions may be thrown when setting a new value for this property:

- `InvalidAccessError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if an attempt was made to set the value to `segments` when the
    initial value is `sequence`.
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md) object is being updated (i.e.,
    its [SourceBuffer.updating](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/updating) property is
    currently `true`), the last media segment appended to this
    `SourceBuffer` is incomplete, or this
    `SourceBuffer` has been removed from the
    [MediaSource](Web-API-MediaSource--4eaee48aa6.md).

## Examples

This snippet sets the `sourceBuffer` mode to `'sequence'` if it
is currently set to `'segments'`, thus setting the play order to the sequence
in which media segments are appended.

```js
const curMode = sourceBuffer.mode;
if (curMode === "segments") {
  sourceBuffer.mode = "sequence";
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/mode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/mode)

## See also

- [MediaSource](Web-API-MediaSource--4eaee48aa6.md)
- [SourceBufferList](https://developer.mozilla.org/en-US/docs/Web/API/SourceBufferList)
