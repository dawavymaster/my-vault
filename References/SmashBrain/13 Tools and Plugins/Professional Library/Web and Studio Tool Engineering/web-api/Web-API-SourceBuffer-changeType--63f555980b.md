---
title: 'MDN — SourceBuffer: changeType() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/changeType
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fc088e3d39f17acb21d44e9513495434573d6bcab31f7044786ae28b31c16091
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 186
---

# MDN — SourceBuffer: changeType() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [MediaSource](Web-API-MediaSource--4eaee48aa6.md) · [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md) · [SourceBuffer: appendBuffer() method](Web-API-SourceBuffer-appendBuffer--ffac47b859.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/changeType) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/sourcebuffer/changetype/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/sourcebuffer/changetype/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.SourceBuffer.changeType`

## Reference text

*[worker availability: see upstream page]*

The **`changeType()`** method of the
[SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md) interface sets the MIME type that future calls to
[appendBuffer()](Web-API-SourceBuffer-appendBuffer--ffac47b859.md) should expect the new media
data to conform to. This makes it possible to change codecs or container type
mid-stream.

One scenario in which this is helpful is to support adapting the media source to
changing bandwidth availability, by transitioning from one codec to another as resource
constraints change.

## Syntax

```js-nolint
changeType(type)
```

### Parameters

- `type`
  - : A string specifying the MIME type that future buffers will conform
    to.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the specified string is empty, rather than indicating a valid MIME type.
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md) is not a member of the parent media source's
    [sourceBuffers](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/sourceBuffers) list, or the buffer's
    [updating](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/updating) property indicates that a previously
    queued [appendBuffer()](Web-API-SourceBuffer-appendBuffer--ffac47b859.md) or
    [remove()](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/remove) is still being processed.
- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the specified MIME type is not supported, or is not supported with the types of
    [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md) objects present in the
    [MediaSource.sourceBuffers](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/sourceBuffers) list.

## Usage notes

If the [readyState](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/readyState) property of the parent [MediaSource](Web-API-MediaSource--4eaee48aa6.md) is set to `"ended"`, calling `changeType()`
will set the `readyState` property to `"open"` and
fire an event named [sourceopen](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/sourceopen_event) at the parent media source.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/changeType)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/changeType)

## See also

- [MediaSource](Web-API-MediaSource--4eaee48aa6.md)
- [SourceBufferList](https://developer.mozilla.org/en-US/docs/Web/API/SourceBufferList)
