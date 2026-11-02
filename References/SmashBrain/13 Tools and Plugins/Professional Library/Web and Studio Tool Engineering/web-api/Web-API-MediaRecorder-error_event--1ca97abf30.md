---
title: 'MDN — MediaRecorder: error event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/error_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a7514971088c2f498078f8e25a609ec38532bf0b156e89e326e31e4b0aea1dd4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 220
---

# MDN — MediaRecorder: error event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [MediaDevices: getUserMedia() method](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md) · [MediaRecorder](Web-API-MediaRecorder--6c3ee6483f.md) · [MediaRecorder: dataavailable event](Web-API-MediaRecorder-dataavailable_event--0c81454b8c.md) · [MediaStream](Web-API-MediaStream--61019d13ad.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/error_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediarecorder/error_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediarecorder/error_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.MediaRecorder.error_event`

## Reference text

The **`error`** event of the [MediaRecorder](Web-API-MediaRecorder--6c3ee6483f.md) interface is fired when an error occurs: for example because recording wasn't allowed or was attempted using an unsupported codec.

This event is not cancelable and does not bubble.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("error", (event) => { })

onerror = (event) => { }
```

## Event type

A [MediaRecorderErrorEvent](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorderErrorEvent). Inherits from [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/error_event)

## Description

### Trigger

A function to be called whenever an error occurs during the recorder's lifetime. In
addition to other general errors that might occur, the following errors are specifically
possible when using the MediaStream Recording API; to determine which occurred, check
the value of [MediaRecorderErrorEvent.error.name](https://developer.mozilla.org/en-US/docs/Web/API/DOMException/name).

- `SecurityError`
  - : The [MediaStream](Web-API-MediaStream--61019d13ad.md) is configured to disallow recording. This may be the
    case, for example, with sources obtained using [getUserMedia()](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md) when the user denies permission to use an input device.
- `InvalidModificationError`
  - : The number of tracks on the stream being recorded has changed. You can't add or
    remove tracks while recording media.
- `UnknownError`
  - : A non-security related error occurred that cannot otherwise be categorized.
    Recording stops, the `MediaRecorder`'s [state](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/state) becomes `inactive`, one last [dataavailable](Web-API-MediaRecorder-dataavailable_event--0c81454b8c.md) event is sent to the `MediaRecorder` with the remaining received data, and finally a [stop](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/stop_event) event is sent.

## Examples

Using [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) to listen for `error` events:

```js
async function record() {
  const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
  const recorder = new MediaRecorder(stream);
  recorder.addEventListener("error", (event) => {
    console.error(`error recording stream: ${event.error.name}`);
  });
  recorder.start();
}

record();
```

The same, but using the `onerror` event handler property:

```js
async function record() {
  const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
  const recorder = new MediaRecorder(stream);
  recorder.onerror = (event) => {
    console.error(`error recording stream: ${event.error.name}`);
  };
  recorder.start();
}

record();
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/error_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/error_event)

## See also

- [Using the MediaStream Recording API](Web-API-MediaStream_Recording_API-Using_the_MediaStream_Recording--522a5469d3.md)
