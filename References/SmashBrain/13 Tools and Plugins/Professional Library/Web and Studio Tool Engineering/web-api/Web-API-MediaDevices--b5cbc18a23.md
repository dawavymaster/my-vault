---
title: MDN — MediaDevices
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5cab52a9f7add471899515ec84b4f2a5371cb3928c1274ac61ea67ac987e629f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 288
---

# MDN — MediaDevices

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [MediaDevices: devicechange event](Web-API-MediaDevices-devicechange_event--a845aa76bc.md) · [MediaDevices: enumerateDevices() method](Web-API-MediaDevices-enumerateDevices--3151361caa.md) · [MediaDevices: getDisplayMedia() method](Web-API-MediaDevices-getDisplayMedia--a364fca208.md) · [MediaDevices: getSupportedConstraints() method](Web-API-MediaDevices-getSupportedConstraints--d75f4cd18a.md) · [MediaDevices: getUserMedia() method](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediadevices/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediadevices/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.MediaDevices`

## Reference text

*[secure context required]*

The **`MediaDevices`** interface of the [Media Capture and Streams API](https://developer.mozilla.org/en-US/docs/Web/API/Media%20Capture%20and%20Streams%20API) provides access to connected media input devices like cameras and microphones, as well as screen sharing. In essence, it lets you obtain access to any hardware source of media data.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices)

## Instance properties

_Inherits properties from its parent interface, [EventTarget](Web-API-EventTarget--2559768534.md)._

## Instance methods

_Inherits methods from its parent interface, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [enumerateDevices()](Web-API-MediaDevices-enumerateDevices--3151361caa.md)
  - : Obtains an array of information about the media input and output devices available on the system.
- [getSupportedConstraints()](Web-API-MediaDevices-getSupportedConstraints--d75f4cd18a.md)
  - : Returns an object indicating which constrainable properties are supported on the [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) interface. See [Media Streams API](Web-API-Media_Capture_and_Streams_API-Constraints--6ece2e7c33.md) to learn more about constraints and how to use them.
- [getDisplayMedia()](Web-API-MediaDevices-getDisplayMedia--a364fca208.md)
  - : Prompts the user to select a display or portion of a display (such as a window) to capture as a [MediaStream](Web-API-MediaStream--61019d13ad.md) for sharing or recording purposes. Returns a promise that resolves to a `MediaStream`.
- [getUserMedia()](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md)
  - : With the user's permission through a prompt, turns on a camera and/or a microphone on the system and provides a [MediaStream](Web-API-MediaStream--61019d13ad.md) containing a video track and/or an audio track with the input.
- [selectAudioOutput()](Web-API-MediaDevices-selectAudioOutput--15fb9a7ca2.md) *[experimental]*
  - : Prompts the user to select a specific audio output device.

## Events

- [devicechange](Web-API-MediaDevices-devicechange_event--a845aa76bc.md)
  - : Fired when a media input or output device is attached to or removed from the user's computer.

## Example

```js
// Put variables in global scope to make them available to the browser console.
const video = document.querySelector("video");
const constraints = {
  audio: false,
  video: true,
};

navigator.mediaDevices
  .getUserMedia(constraints)
  .then((stream) => {
    const videoTracks = stream.getVideoTracks();
    console.log("Got stream with constraints:", constraints);
    console.log(`Using video device: ${videoTracks[0].label}`);
    stream.onremovetrack = () => {
      console.log("Stream ended");
    };
    video.srcObject = stream;
  })
  .catch((error) => {
    if (error.name === "OverconstrainedError") {
      console.error(
        `The resolution ${constraints.video.width.exact}x${constraints.video.height.exact} px is not supported by your device.`,
      );
    } else if (error.name === "NotAllowedError") {
      console.error(
        "You need to grant this page permission to access your camera and microphone.",
      );
    } else {
      console.error(`getUserMedia error: ${error.name}`, error);
    }
  });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices)

## See also

- [Media Capture and Streams API](Web-API-Media_Capture_and_Streams_API--10b7810a4d.md): The API this interface is part of.
- [Screen Capture API](Web-API-Screen_Capture_API--a1d20ba07f.md): The API defining the [getDisplayMedia()](Web-API-MediaDevices-getDisplayMedia--a364fca208.md) method.
- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
- [Navigator.mediaDevices](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/mediaDevices): Returns a reference to a `MediaDevices` object that can be used to access devices.
- [CameraCaptureJS:](https://github.com/chrisjohndigital/CameraCaptureJS) HTML video capture and playback using `MediaDevices` and the MediaStream Recording API
- [OpenLang](https://github.com/chrisjohndigital/OpenLang): HTML video language lab web application using `MediaDevices` and the MediaStream Recording API for video recording
