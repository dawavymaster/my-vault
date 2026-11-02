---
title: 'MDN — SourceBuffer: abort() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/abort
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 852d4388f3309a2586ba48b940ee131292051971cb2924abecc3c2501787c3fd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 210
---

# MDN — SourceBuffer: abort() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [MediaSource](Web-API-MediaSource--4eaee48aa6.md) · [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/abort) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/sourcebuffer/abort/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/sourcebuffer/abort/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.SourceBuffer.abort`

## Reference text

*[worker availability: see upstream page]*

The **`abort()`** method of the [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md)
interface aborts the current segment and resets the segment parser.

## Syntax

```js-nolint
abort()
```

### Parameters

None.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the [MediaSource.readyState](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/readyState) property of the
    parent media source is not equal to `open`, or this
    `SourceBuffer` has been removed from the
    [MediaSource](Web-API-MediaSource--4eaee48aa6.md).

## Examples

The spec description of `abort()` is somewhat confusing — consider for
example step 1 of [reset parser state](https://w3c.github.io/media-source/index.html#sourcebuffer-reset-parser-state). The MSE API is fully asynchronous, but this step seems to suggest a
synchronous (blocking) operation, which doesn't make sense.

Saying that, current implementations can be useful in certain situations, when you want
to stop the current append (or whatever) operation occurring on a source buffer, and then
immediately start performing operations on it again. For example, consider this code:

```js
sourceBuffer.addEventListener("updateend", (ev) => {
  // …
});

sourceBuffer.appendBuffer(buf);
```

Let's say that after the call to `appendBuffer` BUT before the
`updateend` event fires (i.e., a buffer is being appended but the operation
has not yet completed) a user "scrubs" the video seeking to a new point in time. In
this case you would want to manually call `abort()` on the source buffer to
stop the decoding of the current buffer, then fetch and append the newly requested
segment that relates to the current new position of the video.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/abort)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/abort)

## See also

- [MediaSource](Web-API-MediaSource--4eaee48aa6.md)
- [SourceBufferList](https://developer.mozilla.org/en-US/docs/Web/API/SourceBufferList)
