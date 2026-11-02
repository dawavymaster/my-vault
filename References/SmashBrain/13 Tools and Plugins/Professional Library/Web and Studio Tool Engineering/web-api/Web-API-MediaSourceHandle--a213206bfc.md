---
title: MDN — MediaSourceHandle
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaSourceHandle
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 69e3d806ebaaa4f9c1b974234107d5b018ef45bb0bd3de5c749c5c440386a7cd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 217
---

# MDN — MediaSourceHandle

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DedicatedWorkerGlobalScope: postMessage() method](Web-API-DedicatedWorkerGlobalScope-postMessage--3280c83f24.md) · [HTMLMediaElement: play() method](Web-API-HTMLMediaElement-play--5fdbed9676.md) · [HTMLMediaElement: srcObject property](Web-API-HTMLMediaElement-srcObject--9aec70883e.md) · [MediaSource](Web-API-MediaSource--4eaee48aa6.md) · [MediaSource: handle property](Web-API-MediaSource-handle--9506cdb326.md) · [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaSourceHandle) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediasourcehandle/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediasourcehandle/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.MediaSourceHandle`

## Reference text

*[worker availability: see upstream page]*

The **`MediaSourceHandle`** interface of the [Media Source Extensions API](https://developer.mozilla.org/en-US/docs/Web/API/Media%20Source%20Extensions%20API) is a proxy for a [MediaSource](Web-API-MediaSource--4eaee48aa6.md) that can be transferred from a dedicated worker back to the main thread and attached to a media element via its [HTMLMediaElement.srcObject](Web-API-HTMLMediaElement-srcObject--9aec70883e.md) property. `MediaSource` objects are not transferable because they are event targets, hence the need for `MediaSourceHandle`s.

It can be accessed via the [MediaSource.handle](Web-API-MediaSource-handle--9506cdb326.md) property.

Each `MediaSource` object created inside a dedicated worker has its own distinct `MediaSourceHandle`. The `MediaSource.handle` getter will always return the `MediaSourceHandle` instance specific to the associated dedicated worker `MediaSource` instance. If the handle has already been transferred to the main thread using [postMessage()](Web-API-DedicatedWorkerGlobalScope-postMessage--3280c83f24.md), the handle instance in the worker is technically detached and can't be transferred again.

`MediaSourceHandle` is a [transferable object](Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md).

## Instance properties

None.

## Instance methods

None.

## Examples

The [handle](Web-API-MediaSource-handle--9506cdb326.md) property can be accessed inside a dedicated worker and the resulting `MediaSourceHandle` object is then transferred over to the thread that created the worker (in this case the main thread) via a [postMessage()](Web-API-DedicatedWorkerGlobalScope-postMessage--3280c83f24.md) call:

```js
// Inside dedicated worker
let mediaSource = new MediaSource();
let handle = mediaSource.handle;
// Transfer the handle to the context that created the worker
postMessage({ arg: handle }, [handle]);

mediaSource.addEventListener("sourceopen", () => {
  // Await sourceopen on MediaSource before creating SourceBuffers
  // and populating them with fetched media — MediaSource won't
  // accept creation of SourceBuffers until it is attached to the
  // HTMLMediaElement and its readyState is "open"
});
```

Over in the main thread, we receive the handle via a [message](https://developer.mozilla.org/en-US/docs/Web/API/Worker/message_event) event handler, attach it to a [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) via its [HTMLMediaElement.srcObject](Web-API-HTMLMediaElement-srcObject--9aec70883e.md) property, and [play](Web-API-HTMLMediaElement-play--5fdbed9676.md) the video:

```js
worker.addEventListener("message", (msg) => {
  let mediaSourceHandle = msg.data.arg;
  video.srcObject = mediaSourceHandle;
  video.play();
});
```

> [!NOTE]
> `MediaSourceHandle`s cannot be successfully transferred into or via a shared worker or service worker.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaSourceHandle)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaSourceHandle)

## See also

- [MSE-in-Workers Demo by Matt Wolenetz](https://wolenetz.github.io/mse-in-workers-demo/mse-in-workers-demo.html)
- [Media Source Extensions API](https://developer.mozilla.org/en-US/docs/Web/API/Media%20Source%20Extensions%20API)
- [MediaSource](Web-API-MediaSource--4eaee48aa6.md)
- [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md)
