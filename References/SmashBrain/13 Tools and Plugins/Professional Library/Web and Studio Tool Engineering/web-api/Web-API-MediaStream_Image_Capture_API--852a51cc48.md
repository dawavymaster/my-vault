---
title: MDN — MediaStream Image Capture API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaStream_Image_Capture_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bd4702c46d7b18b28a191b32b9e7bc4a040671ca48987bbcd7458ec074d13a65
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 275
---

# MDN — MediaStream Image Capture API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [ImageCapture](Web-API-ImageCapture--e2bf4fc286.md) · [MediaDevices: getUserMedia() method](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md) · [MediaStream](Web-API-MediaStream--61019d13ad.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [MediaStreamTrack: applyConstraints() method](Web-API-MediaStreamTrack-applyConstraints--207be8176d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaStream_Image_Capture_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediastream_image_capture_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediastream_image_capture_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.ImageCapture`

## Reference text

[MDN DefaultAPISidebar — Image Capture API](https://developer.mozilla.org/en-US/docs/Web/API/MediaStream_Image_Capture_API)

The **MediaStream Image Capture API** is an API for capturing images or videos from a photographic device. In addition to capturing data, it also allows you to retrieve information about device capabilities such as image size, red-eye reduction and whether or not there is a flash and what they are currently set to. Conversely, the API allows the capabilities to be configured within the constraints what the device allows.

## MediaStream image capture concepts and usage

The process of retrieving an image or video stream happens as described below. The example code is adapted from [Chrome's Image Capture examples](https://googlechrome.github.io/samples/image-capture/).

First, get a reference to a device by calling [MediaDevices.getUserMedia()](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md). The example below says give me whatever video device is available, though the `getUserMedia()` method allows more specific capabilities to be requested. This method returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a [MediaStream](Web-API-MediaStream--61019d13ad.md) object.

```js
navigator.mediaDevices.getUserMedia({ video: true }).then((mediaStream) => {
  // Do something with the stream.
});
```

Next, isolate the visual part of the media stream. Do this by calling [MediaStream.getVideoTracks()](https://developer.mozilla.org/en-US/docs/Web/API/MediaStream/getVideoTracks). This returns an array of [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) objects. The code below assumes that the first item in the `MediaStreamTrack` array is the one to use. You can use the properties of the `MediaStreamTrack` objects to select the one you need.

```js
const track = mediaStream.getVideoTracks()[0];
```

At this point, you might want to configure the device capabilities before capturing an image. You can do this by calling [applyConstraints()](Web-API-MediaStreamTrack-applyConstraints--207be8176d.md) on the track object before doing anything else.

```js
let zoom = document.querySelector("#zoom");
const capabilities = track.getCapabilities();
// Check whether zoom is supported or not.
if (!capabilities.zoom) {
  return;
}
track.applyConstraints({ advanced: [{ zoom: zoom.value }] });
```

Finally, pass the `MediaStreamTrack` object to the [ImageCapture()](https://developer.mozilla.org/en-US/docs/Web/API/ImageCapture/ImageCapture) constructor. Though a `MediaStream` holds several types of tracks and provides multiple methods for retrieving them, the ImageCapture constructor will throw a [DOMException](Web-API-DOMException--e2b088cb9e.md) of type `NotSupportedError` if [MediaStreamTrack.kind](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/kind) is not `"video"`.

```js
let imageCapture = new ImageCapture(track);
```

## Interfaces

- [ImageCapture](Web-API-ImageCapture--e2bf4fc286.md)
  - : An interface for capturing images from a photographic device referenced through a valid [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaStream_Image_Capture_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaStream_Image_Capture_API)

## See also

- [MediaStream](Web-API-MediaStream--61019d13ad.md)
- [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md)
