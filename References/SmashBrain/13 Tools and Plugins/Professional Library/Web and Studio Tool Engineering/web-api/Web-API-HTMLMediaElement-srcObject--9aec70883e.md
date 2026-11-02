---
title: 'MDN — HTMLMediaElement: srcObject property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/srcObject
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: faa888b3f790910ba862e92f271701bc742bfc2541423b8b5bb9a7268e50534c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 357
---

# MDN — HTMLMediaElement: srcObject property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [DedicatedWorkerGlobalScope: postMessage() method](Web-API-DedicatedWorkerGlobalScope-postMessage--3280c83f24.md) · [File](Web-API-File--8e419181af.md) · [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) · [HTMLMediaElement: play() method](Web-API-HTMLMediaElement-play--5fdbed9676.md) · [MediaSource](Web-API-MediaSource--4eaee48aa6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/srcObject) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmediaelement/srcobject/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmediaelement/srcobject/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLMediaElement.srcObject`

## Reference text

The **`srcObject`** property of the
[HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) interface sets or returns the object which serves as
the source of the media associated with the [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md), or `null` if not assigned.

The object can be a [MediaStream](Web-API-MediaStream--61019d13ad.md), a [MediaSource](Web-API-MediaSource--4eaee48aa6.md), a
[Blob](Web-API-Blob--ebae84163e.md), or a [File](Web-API-File--8e419181af.md) (which inherits from `Blob`).

> [!NOTE]
> As of March 2020, only Safari has full support for `srcObject`, i.e., using `MediaSource`, `MediaStream`, `Blob`, and `File` objects as values. Other browsers support `MediaStream` objects; until they catch up, consider falling back to creating a URL with [URL.createObjectURL()](Web-API-URL-createObjectURL_static--a6930fe5f6.md) and assigning it to [HTMLMediaElement.src](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/src) (see below for an example). In addition, as of version 108 Chromium supports attaching a dedicated worker `MediaSource` object by assigning that object's [MediaSourceHandle](Web-API-MediaSourceHandle--a213206bfc.md) instance (transferred from the worker) to `srcObject`.

## Value

A [MediaStream](Web-API-MediaStream--61019d13ad.md), [MediaSource](Web-API-MediaSource--4eaee48aa6.md), [Blob](Web-API-Blob--ebae84163e.md), or
[File](Web-API-File--8e419181af.md) object (though see the compatibility table for what is actually
supported), or `null` if not assigned.

## Usage notes

Older versions of the Media Source specification required using
[URL.createObjectURL()](Web-API-URL-createObjectURL_static--a6930fe5f6.md) to create an object URL then
setting [src](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/src) to that URL. Now you can just set
`srcObject` to the [MediaStream](Web-API-MediaStream--61019d13ad.md) directly.

## Examples

### Basic example

In this example, a [MediaStream](Web-API-MediaStream--61019d13ad.md) from a camera is assigned to a
newly-created [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element.

```js
const mediaStream = await navigator.mediaDevices.getUserMedia({ video: true });
const video = document.createElement("video");
video.srcObject = mediaStream;
```

In this example, a new [MediaSource](Web-API-MediaSource--4eaee48aa6.md) is assigned to a newly-created
[video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element.

```js
const mediaSource = new MediaSource();
const video = document.createElement("video");
video.srcObject = mediaSource;
```

### Supporting fallback to the src property

The examples below support older browser versions that require you to create an object
URL and assign it to `src` if `srcObject` isn't supported.

First, a [MediaStream](Web-API-MediaStream--61019d13ad.md) from a camera is assigned to a newly-created
[video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element, with fallback for older browsers.

```js
const mediaStream = await navigator.mediaDevices.getUserMedia({ video: true });
const video = document.createElement("video");
if ("srcObject" in video) {
  video.srcObject = mediaStream;
} else {
  // Avoid using this in new browsers, as it is going away.
  video.src = URL.createObjectURL(mediaStream);
}
```

Second, a new [MediaSource](Web-API-MediaSource--4eaee48aa6.md) is assigned to a newly-created
[video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element, with fallback for older browsers and browsers that
don't yet support assignment of [MediaSource](Web-API-MediaSource--4eaee48aa6.md) directly.

```js
const mediaSource = new MediaSource();
const video = document.createElement("video");
// Older browsers may not have srcObject
if ("srcObject" in video) {
  try {
    video.srcObject = mediaSource;
  } catch (err) {
    if (err.name !== "TypeError") {
      throw err;
    }
    // Even if they do, they may only support MediaStream
    video.src = URL.createObjectURL(mediaSource);
  }
} else {
  video.src = URL.createObjectURL(mediaSource);
}
```

### Constructing a `MediaSource` in a worker and passing it to the main thread to play

The [MediaSource.handle](Web-API-MediaSource-handle--9506cdb326.md) property can be accessed inside a dedicated worker and the resulting [MediaSourceHandle](Web-API-MediaSourceHandle--a213206bfc.md) object is then transferred over to the thread that created the worker (in this case the main thread) via a [postMessage()](Web-API-DedicatedWorkerGlobalScope-postMessage--3280c83f24.md) call:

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

Over in the main thread, we receive the handle via a [message](https://developer.mozilla.org/en-US/docs/Web/API/Worker/message_event) event handler, attach it to a [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) via its `HTMLMediaElement.srcObject` property, and [play](Web-API-HTMLMediaElement-play--5fdbed9676.md) the video:

```js
worker.addEventListener("message", (msg) => {
  let mediaSourceHandle = msg.data.arg;
  video.srcObject = mediaSourceHandle;
  video.play();
});
```

> [!NOTE]
> [MediaSourceHandle](Web-API-MediaSourceHandle--a213206bfc.md)s cannot be successfully transferred into or via a shared worker or service worker.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/srcObject)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/srcObject)
