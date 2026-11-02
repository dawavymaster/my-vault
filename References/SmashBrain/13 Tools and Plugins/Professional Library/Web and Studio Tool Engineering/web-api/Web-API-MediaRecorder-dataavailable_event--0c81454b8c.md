---
title: 'MDN — MediaRecorder: dataavailable event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/dataavailable_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: feda1f98c195cf62f7dd87bd71c36a3839ac2dd727d505b9b9834669225d1d1b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 415
---

# MDN — MediaRecorder: dataavailable event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [BlobEvent](Web-API-BlobEvent--5db2ea535d.md) · [Event](Web-API-Event--dafe6b375e.md) · [Event: timeStamp property](Web-API-Event-timeStamp--23de4a67ec.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [MediaRecorder](Web-API-MediaRecorder--6c3ee6483f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/dataavailable_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediarecorder/dataavailable_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediarecorder/dataavailable_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.MediaRecorder.dataavailable_event`

## Reference text

The **`dataavailable`** event of the [MediaRecorder](Web-API-MediaRecorder--6c3ee6483f.md) interface is fired when the MediaRecorder delivers media
data to your application for its use. The data is provided in a [Blob](Web-API-Blob--ebae84163e.md)
object that contains the data. This occurs in four situations:

- When the media stream ends, any media data not already delivered to your
  `ondataavailable` handler is passed in a single [Blob](Web-API-Blob--ebae84163e.md).
- When [MediaRecorder.stop()](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/stop) is called, all media data which has been
  captured since recording began or the last time a `dataavailable` event
  occurred is delivered in a [Blob](Web-API-Blob--ebae84163e.md); after this, capturing ends.
- When [MediaRecorder.requestData()](Web-API-MediaRecorder-requestData--64eba5a5a1.md) is called, all media data which has
  been captured since recording began or the last time a `dataavailable`
  event occurred is delivered; then a new `Blob` is created and media capture
  continues into that blob.
- If a `timeslice` property was passed into the
  [MediaRecorder.start()](Web-API-MediaRecorder-start--02d36d0576.md) method that started media capture, a
  `dataavailable` event is fired every `timeslice` milliseconds.
  That means that normally, each blob will have a specific time duration (except the last blob,
  which might be shorter, since it would be whatever is left over since the last event).
  So if the method call looked like this — `recorder.start(1000);` — the
  `dataavailable` event would fire after each second of media capture, and
  our event handler would be called every second with a blob of media data that's one
  second long. You can use `timeslice` alongside
  [MediaRecorder.stop()](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/stop) and [MediaRecorder.requestData()](Web-API-MediaRecorder-requestData--64eba5a5a1.md) to
  produce multiple same-length blobs plus other shorter blobs as well.

> [!NOTE]
> Like other time values in web APIs, `timeslice` is not exact and the real intervals may be delayed due to other pending tasks, browser features (pausing the camera and microphone in Safari), browser-specific behaviors (locking the screen while recording on Chrome on Android pauses the `dataavailable` event), or other browser bugs. Such scenarios can also lead to significantly larger chunks.
>
> Therefore, don't rely on `timeslice` and the number of chunks received to calculate the time elapsed, because errors may accumulate. Instead, keep a separate timer using [Event.timeStamp](Web-API-Event-timeStamp--23de4a67ec.md) or similar, that records the total time elapsed since starting.

The [Blob](Web-API-Blob--ebae84163e.md) containing the media data is available in the `dataavailable` event's `data` property.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("dataavailable", (event) => { })

ondataavailable = (event) => { }
```

## Event type

A [BlobEvent](Web-API-BlobEvent--5db2ea535d.md). Inherits from [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/dataavailable_event)

## Example

```js
const chunks = [];

mediaRecorder.onstop = (e) => {
  console.log("data available after MediaRecorder.stop() called.");

  const audio = document.createElement("audio");
  audio.controls = true;
  const blob = new Blob(chunks, { type: mediaRecorder.mimeType });
  const audioURL = window.URL.createObjectURL(blob);
  audio.src = audioURL;
  console.log("recorder stopped");
};

mediaRecorder.ondataavailable = (e) => {
  chunks.push(e.data);
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/dataavailable_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/dataavailable_event)

## See also

- [Using the MediaStream Recording API](Web-API-MediaStream_Recording_API--de99f33d53.md)
- [Web Dictaphone](https://mdn.github.io/dom-examples/media/web-dictaphone/): MediaRecorder +
  getUserMedia + Web Audio API visualization demo, by [Chris Mills](https://github.com/chrisdavidmills) ([source on GitHub](https://github.com/mdn/dom-examples/tree/main/media/web-dictaphone).)
- [simpl.info MediaStream Recording demo](https://simpl.info/mediarecorder/), by [Sam Dutton](https://github.com/samdutton).
- [Navigator.getUserMedia()](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/getUserMedia)
- [Dealing with huge MediaRecorder chunks](https://blog.addpipe.com/dealing-with-huge-mediarecorder-slices/) on addpipe.com (2024)
