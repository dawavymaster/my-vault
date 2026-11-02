---
title: 'MDN — MediaRecorder: pause() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/pause
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7022782c21a5e73379e1bb2f308ada843e68bc1d621945d8e06edc73a244a89a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 159
---

# MDN — MediaRecorder: pause() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [MediaRecorder](Web-API-MediaRecorder--6c3ee6483f.md) · [Using the MediaStream Recording API](Web-API-MediaStream_Recording_API-Using_the_MediaStream_Recording--522a5469d3.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/pause) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediarecorder/pause/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediarecorder/pause/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.MediaRecorder.pause`

## Reference text

The **`pause()`** method of the [MediaRecorder](Web-API-MediaRecorder--6c3ee6483f.md) interface is used
to pause recording of media streams.

When a `MediaRecorder` object's `pause()` method is called, the
browser queues a task that runs the below steps:

1. If [MediaRecorder.state](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/state) is "inactive", raise a DOM
   `InvalidState` error and terminate these steps. If not, continue to the
   next step.
2. Set [MediaRecorder.state](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/state) to "paused".
3. Stop gathering data into the current [Blob](Web-API-Blob--ebae84163e.md), but keep it available so
   that recording can be resumed later on.
4. Raise a [pause](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/pause_event) event.

## Syntax

```js-nolint
pause()
```

### Parameters

None.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the `MediaRecorder` is currently `"inactive"`; you cannot pause
    the recording if the `MediaRecorder` is not active. If you call `pause()` while already paused,
    the method silently does nothing.

## Examples

```js
pause.onclick = () => {
  mediaRecorder.pause();
  console.log("recording paused");
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/pause)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/pause)

## See also

- [Using the MediaStream Recording API](Web-API-MediaStream_Recording_API-Using_the_MediaStream_Recording--522a5469d3.md)
- [Web Dictaphone](https://mdn.github.io/dom-examples/media/web-dictaphone/): MediaRecorder +
  getUserMedia + Web Audio API visualization demo, by [Chris Mills](https://github.com/chrisdavidmills) ([source on GitHub](https://github.com/mdn/dom-examples/tree/main/media/web-dictaphone).)
- [simpl.info MediaStream Recording demo](https://simpl.info/mediarecorder/), by [Sam Dutton](https://github.com/samdutton).
- [Navigator.getUserMedia](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/getUserMedia)
