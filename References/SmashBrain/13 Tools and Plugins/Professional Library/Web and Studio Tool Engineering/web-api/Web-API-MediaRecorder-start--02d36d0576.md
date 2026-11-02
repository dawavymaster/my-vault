---
title: 'MDN — MediaRecorder: start() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/start
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 922a49222d5051a172450b5c6ef7c108f5dae84a69e12ad4626a8cd5af9bc1fe
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 518
---

# MDN — MediaRecorder: start() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [MediaDevices: getUserMedia() method](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md) · [MediaRecorder](Web-API-MediaRecorder--6c3ee6483f.md) · [MediaRecorder: dataavailable event](Web-API-MediaRecorder-dataavailable_event--0c81454b8c.md) · [MediaRecorder: error event](Web-API-MediaRecorder-error_event--1ca97abf30.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/start) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediarecorder/start/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediarecorder/start/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.MediaRecorder.start`

## Reference text

The **`start()`** method of the [MediaRecorder](Web-API-MediaRecorder--6c3ee6483f.md) interface begins recording media into one or more [Blob](Web-API-Blob--ebae84163e.md) objects.

You can
record the entire duration of the media into a single `Blob` (or until you
call [requestData()](Web-API-MediaRecorder-requestData--64eba5a5a1.md)), or you can specify the
number of milliseconds to record at a time. Then, each time that amount of media has
been recorded, an event will be delivered to let you act upon the recorded media, while
a new `Blob` is created to record the next slice of the media.

Assuming the `MediaRecorder`'s [state](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/state)
is `inactive`, `start()` sets the `state` to
`recording`, then begins capturing media from the input stream. A
`Blob` is created and the data is collected in it until the time slice period
elapses or the source media ends. Each time a `Blob` is filled up to that
point (the timeslice duration or the end-of-media, if no slice duration was provided), a
[dataavailable](Web-API-MediaRecorder-dataavailable_event--0c81454b8c.md) event is sent to the `MediaRecorder` with the
recorded data. If the source is still playing, a new `Blob` is created and
recording continues into that, and so forth.

When the source stream ends, `state` is set to `inactive` and
data gathering stops. A final [dataavailable](Web-API-MediaRecorder-dataavailable_event--0c81454b8c.md) event is sent to the
`MediaRecorder`, followed by a [stop](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/stop_event) event.

> [!NOTE]
> If the browser is unable to start recording or continue
> recording, it will raise an [error](Web-API-MediaRecorder-error_event--1ca97abf30.md) event, followed by a
> [dataavailable](Web-API-MediaRecorder-dataavailable_event--0c81454b8c.md) event containing the `Blob` it
> has gathered, followed by the [stop](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/stop_event) event.

## Syntax

```js-nolint
start()
start(timeslice)
```

### Parameters

- `timeslice` *[optional]*
  - : The number of milliseconds to record into each [Blob](Web-API-Blob--ebae84163e.md). If this
    parameter isn't included, the entire media duration is recorded into a single
    `Blob` unless the [requestData()](Web-API-MediaRecorder-requestData--64eba5a5a1.md)
    method is called to obtain the `Blob` and trigger the creation of a new
    `Blob` into which the media continues to be recorded.

    > [!NOTE]
    > Like other time values in web APIs, `timeslice` is not exact and the real intervals may be slightly longer due to other pending tasks before the creation of the next blob.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

Errors that can be detected immediately are thrown as DOM exceptions. All other errors
are reported through [error](Web-API-MediaRecorder-error_event--1ca97abf30.md) events sent to the `MediaRecorder`
object. You can implement the [onerror](Web-API-MediaRecorder-error_event--1ca97abf30.md) event
handler to respond to these errors.

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the `MediaRecorder` is not in the `inactive` state; you cannot
    start recording media if it is already being recorded. See the
    [state](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/state) property.
- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if:
    - The media stream you are attempting to record is inactive.
    - One or more of the stream's tracks is in a format that cannot be recorded using the current configuration
    - The `videoKeyFrameIntervalDuration` and `videoKeyFrameIntervalCount` parameter are both specified when creating the `MediaRecorder`.
- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the [MediaStream](Web-API-MediaStream--61019d13ad.md) is configured to disallow recording. This may be the
    case, for example, with sources obtained using [getUserMedia()](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md) when the user denies permission to use an input device. This
    exception may also be delivered as an [error](Web-API-MediaRecorder-error_event--1ca97abf30.md) event if
    the security options for the source media change after recording begins.

## Examples

```js
record.onclick = () => {
  mediaRecorder.start();
  console.log("recorder started");
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/start)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/start)

## See also

- [Using the MediaStream Recording API](Web-API-MediaStream_Recording_API-Using_the_MediaStream_Recording--522a5469d3.md)
- [Web Dictaphone](https://mdn.github.io/dom-examples/media/web-dictaphone/): MediaRecorder +
  getUserMedia + Web Audio API visualization demo, by [Chris Mills](https://github.com/chrisdavidmills) ([source on GitHub](https://github.com/mdn/dom-examples/tree/main/media/web-dictaphone).)
- [simpl.info MediaStream Recording demo](https://simpl.info/mediarecorder/), by [Sam Dutton](https://github.com/samdutton).
- [getUserMedia()](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md)
