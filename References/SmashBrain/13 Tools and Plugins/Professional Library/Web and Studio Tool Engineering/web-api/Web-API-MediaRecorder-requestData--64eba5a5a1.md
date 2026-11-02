---
title: 'MDN — MediaRecorder: requestData() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/requestData
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 032aa4a9e93cdd54a8290f7cc0ef8ce477698bec78b825faa863f8b74129dc20
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 175
---

# MDN — MediaRecorder: requestData() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [MediaRecorder](Web-API-MediaRecorder--6c3ee6483f.md) · [MediaRecorder: dataavailable event](Web-API-MediaRecorder-dataavailable_event--0c81454b8c.md) · [Using the MediaStream Recording API](Web-API-MediaStream_Recording_API-Using_the_MediaStream_Recording--522a5469d3.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/requestData) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediarecorder/requestdata/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediarecorder/requestdata/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.MediaRecorder.requestData`

## Reference text

The **`requestData()`**
method of the [MediaRecorder](Web-API-MediaRecorder--6c3ee6483f.md) interface is used to raise a [dataavailable](Web-API-MediaRecorder-dataavailable_event--0c81454b8c.md) event containing a
[Blob](Web-API-Blob--ebae84163e.md) object of the captured media as it was when the method was
called. This can then be grabbed and manipulated as you wish.

When the `requestData()` method is invoked, the browser queues a task that
runs the following steps:

1. If [MediaRecorder.state](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/state) is "inactive", raise a DOM
   `InvalidState` error and terminate these steps. If
   [MediaRecorder.state](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/state) is not "inactive", continue to the next step.
2. Raise a [dataavailable](Web-API-MediaRecorder-dataavailable_event--0c81454b8c.md) event containing a [Blob](Web-API-Blob--ebae84163e.md) of the
   currently captured data (the Blob is available under the event's `data`
   attribute.)
3. Create a new Blob and place subsequently captured data into it.

## Syntax

```js-nolint
requestData()
```

### Parameters

None.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the `MediaRecorder` is currently `"inactive"`; you cannot capture
    the recording if the `MediaRecorder` is not active.

## Examples

```js
captureMedia.onclick = () => {
  mediaRecorder.requestData();
  // makes snapshot available of data so far
  // ondataavailable fires, then capturing continues
  // in new Blob
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/requestData)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/requestData)

## See also

- [Using the MediaStream Recording API](Web-API-MediaStream_Recording_API-Using_the_MediaStream_Recording--522a5469d3.md)
- [Web Dictaphone](https://mdn.github.io/dom-examples/media/web-dictaphone/): MediaRecorder +
  getUserMedia + Web Audio API visualization demo, by [Chris Mills](https://github.com/chrisdavidmills) ([source on GitHub](https://github.com/mdn/dom-examples/tree/main/media/web-dictaphone).)
- [simpl.info MediaStream Recording demo](https://simpl.info/mediarecorder/), by [Sam Dutton](https://github.com/samdutton).
- [Navigator.getUserMedia()](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/getUserMedia)
