---
title: MDN — MediaRecorder
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f4725c988d2bf3630931e7090fc17f83f3d85e94dfc257f9e3a82a70c1b94c15
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 524
---

# MDN — MediaRecorder

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [BlobEvent](Web-API-BlobEvent--5db2ea535d.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [MediaDevices: getUserMedia() method](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md) · [MediaRecorder: MediaRecorder() constructor](Web-API-MediaRecorder-MediaRecorder--8f8e2bf9df.md) · [MediaRecorder: dataavailable event](Web-API-MediaRecorder-dataavailable_event--0c81454b8c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediarecorder/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediarecorder/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.MediaRecorder`

## Reference text

The **`MediaRecorder`** interface of the [MediaStream Recording API](Web-API-MediaStream_Recording_API--de99f33d53.md) provides functionality to easily record media. It is created using the [MediaRecorder()](Web-API-MediaRecorder-MediaRecorder--8f8e2bf9df.md) constructor.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder)

## Constructor

- [MediaRecorder()](Web-API-MediaRecorder-MediaRecorder--8f8e2bf9df.md)
  - : Creates a new `MediaRecorder` object, given a [MediaStream](Web-API-MediaStream--61019d13ad.md) to record. Options are available to do things like set the container's MIME type (such as `"video/webm"` or `"video/mp4"`) and the bit rates of the audio and video tracks or a single overall bit rate.

## Instance properties

- [MediaRecorder.mimeType](Web-API-MediaRecorder-mimeType--ee5788b2e1.md) *[read-only]*
  - : Returns the MIME type that was selected as the recording container for the `MediaRecorder` object when it was created.
- [MediaRecorder.state](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/state) *[read-only]*
  - : Returns the current state of the `MediaRecorder` object (`inactive`, `recording`, or `paused`.)
- [MediaRecorder.stream](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/stream) *[read-only]*
  - : Returns the stream that was passed into the constructor when the `MediaRecorder` was created.
- [MediaRecorder.videoBitsPerSecond](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/videoBitsPerSecond) *[read-only]*
  - : Returns the video encoding bit rate in use. This may differ from the bit rate specified in the constructor (if it was provided).
- [MediaRecorder.audioBitsPerSecond](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/audioBitsPerSecond) *[read-only]*
  - : Returns the audio encoding bit rate in use. This may differ from the bit rate specified in the constructor (if it was provided).
- [MediaRecorder.audioBitrateMode](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/audioBitrateMode) *[read-only]* *[experimental]*
  - : Returns the bitrate mode used to encode audio tracks.

## Static methods

- [MediaRecorder.isTypeSupported()](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/isTypeSupported_static)
  - : A static method which returns a `true` or `false` value indicating if the given MIME media type is supported by the current user agent.

## Instance methods

- [MediaRecorder.pause()](Web-API-MediaRecorder-pause--983d2fc5c5.md)
  - : Pauses the recording of media.
- [MediaRecorder.requestData()](Web-API-MediaRecorder-requestData--64eba5a5a1.md)
  - : Requests a [Blob](Web-API-Blob--ebae84163e.md) containing the saved data received thus far (or since the last time `requestData()` was called). After calling this method, recording continues, but in a new `Blob`.
- [MediaRecorder.resume()](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/resume)
  - : Resumes recording of media after having been paused.
- [MediaRecorder.start()](Web-API-MediaRecorder-start--02d36d0576.md)
  - : Begins recording media; this method can optionally be passed a `timeslice` argument with a value in milliseconds. If this is specified, the media will be captured in separate chunks of that duration, rather than the default behavior of recording the media in a single large chunk.
- [MediaRecorder.stop()](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/stop)
  - : Stops recording, at which point a [dataavailable](Web-API-MediaRecorder-dataavailable_event--0c81454b8c.md) event containing the final `Blob` of saved data is fired. No more recording occurs.

## Events

Listen to these events using `addEventListener()` or by assigning an event listener to the `oneventname` property of this interface.

- [dataavailable](Web-API-MediaRecorder-dataavailable_event--0c81454b8c.md)
  - : Fires periodically each time `timeslice` milliseconds of media have been recorded (or when the entire media has been recorded, if `timeslice` wasn't specified). The event, of type [BlobEvent](Web-API-BlobEvent--5db2ea535d.md), contains the recorded media in its [data](https://developer.mozilla.org/en-US/docs/Web/API/BlobEvent/data) property.
- [error](Web-API-MediaRecorder-error_event--1ca97abf30.md)
  - : Fired when there are fatal errors that stop recording. The received event is based on the [MediaRecorderErrorEvent](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorderErrorEvent) interface, whose [error](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorderErrorEvent/error) property contains a [DOMException](Web-API-DOMException--e2b088cb9e.md) that describes the actual error that occurred.
- [pause](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/pause_event)
  - : Fired when media recording is paused.
- [resume](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/resume_event)
  - : Fired when media recording resumes after being paused.
- [start](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/start_event)
  - : Fired when media recording starts.
- [stop](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/stop_event)
  - : Fired when media recording ends, either when the [MediaStream](Web-API-MediaStream--61019d13ad.md) ends, or after the [MediaRecorder.stop()](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/stop) method is called.

## Example

```js
if (navigator.mediaDevices) {
  console.log("getUserMedia supported.");

  const constraints = { audio: true };
  let chunks = [];

  navigator.mediaDevices
    .getUserMedia(constraints)
    .then((stream) => {
      const mediaRecorder = new MediaRecorder(stream);

      record.onclick = () => {
        mediaRecorder.start();
        console.log(mediaRecorder.state);
        console.log("recorder started");
        record.style.background = "red";
        record.style.color = "black";
      };

      stop.onclick = () => {
        mediaRecorder.stop();
        console.log(mediaRecorder.state);
        console.log("recorder stopped");
        record.style.background = "";
        record.style.color = "";
      };

      mediaRecorder.onstop = (e) => {
        console.log("data available after MediaRecorder.stop() called.");

        const clipName = prompt("Enter a name for your sound clip");

        const clipContainer = document.createElement("article");
        const clipLabel = document.createElement("p");
        const audio = document.createElement("audio");
        const deleteButton = document.createElement("button");
        const mainContainer = document.querySelector("body");

        clipContainer.classList.add("clip");
        audio.setAttribute("controls", "");
        deleteButton.textContent = "Delete";
        clipLabel.textContent = clipName;

        clipContainer.appendChild(audio);
        clipContainer.appendChild(clipLabel);
        clipContainer.appendChild(deleteButton);
        mainContainer.appendChild(clipContainer);

        audio.controls = true;
        const blob = new Blob(chunks, { type: "audio/ogg; codecs=opus" });
        chunks = [];
        const audioURL = URL.createObjectURL(blob);
        audio.src = audioURL;
        console.log("recorder stopped");

        deleteButton.onclick = (e) => {
          const evtTgt = e.target;
          evtTgt.parentNode.parentNode.removeChild(evtTgt.parentNode);
        };
      };

      mediaRecorder.ondataavailable = (e) => {
        chunks.push(e.data);
      };
    })
    .catch((err) => {
      console.error(`The following error occurred: ${err}`);
    });
}
```

> [!NOTE]
> This code sample is inspired by the Web Dictaphone demo. Some lines have been omitted for brevity; [refer to the source](https://github.com/mdn/dom-examples/tree/main/media/web-dictaphone) for the complete code.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder)

## See also

- [Using the MediaStream Recording API](Web-API-MediaStream_Recording_API-Using_the_MediaStream_Recording--522a5469d3.md)
- [Web Dictaphone](https://mdn.github.io/dom-examples/media/web-dictaphone/): MediaRecorder + getUserMedia + Web Audio API visualization demo, by [Chris Mills](https://github.com/chrisdavidmills) ([source on GitHub](https://github.com/mdn/dom-examples/tree/main/media/web-dictaphone).)
- [Recording a media element](Web-API-MediaStream_Recording_API-Recording_a_media_element--057a7731ed.md)
- [simpl.info MediaStream Recording demo](https://simpl.info/mediarecorder/), by [Sam Dutton](https://github.com/samdutton).
- [MediaDevices.getUserMedia()](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md)
- [OpenLang](https://github.com/chrisjohndigital/OpenLang): HTML video language lab web application using MediaDevices and the MediaStream Recording API for video recording ([source on GitHub](https://github.com/chrisjohndigital/OpenLang))
