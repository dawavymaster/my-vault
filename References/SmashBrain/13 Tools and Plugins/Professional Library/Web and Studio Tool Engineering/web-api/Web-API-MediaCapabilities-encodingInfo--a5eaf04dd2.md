---
title: 'MDN — MediaCapabilities: encodingInfo() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaCapabilities/encodingInfo
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 83e31ceef6c716225b73654c1939f4cdd8fe62f1aebaf00327b9983e28e566d2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 419
---

# MDN — MediaCapabilities: encodingInfo() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [MediaCapabilities](Web-API-MediaCapabilities--3844645eb5.md) · [MediaCapabilities: decodingInfo() method](Web-API-MediaCapabilities-decodingInfo--a26f7112f0.md) · [MediaRecorder](Web-API-MediaRecorder--6c3ee6483f.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaCapabilities/encodingInfo) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediacapabilities/encodinginfo/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediacapabilities/encodinginfo/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.MediaCapabilities.encodingInfo`

## Reference text

*[worker availability: see upstream page]*

The **`encodingInfo()`** method of the [MediaCapabilities](Web-API-MediaCapabilities--3844645eb5.md) interface returns a promise that fulfills with the tested media configuration's capabilities for encoding media.
This contains the three boolean properties `supported`, `smooth`, and `powerefficient`, which describe how compatible the device is with the type of media.

## Syntax

```js-nolint
encodingInfo(configuration)
```

### Parameters

- `configuration`
  - : An object with a property `type` and _either_ a `video` or `audio` property containing a configuration of the appropriate type: <!-- MediaEncodingConfiguration in the spec -->
    - `type`
      - : The type of media being tested. This takes one of two values:
        - `record`
          - : Represents a configuration for recording of media, e.g., using [MediaRecorder](Web-API-MediaRecorder--6c3ee6483f.md).
        - `webrtc`
          - : Represents a configuration meant to be transmitted over electronic means (e.g., using [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md)).
        - `transmission` [Upstream template: non-standard_inline]
          - : A synonym of `webrtc`.

    - `video`
      - : Configuration object for a video media source.
        This has the following properties: <!-- VideoConfiguration in the spec -->
        - `contentType`
          - : String containing a valid video MIME type, and (optionally) a [`codecs` parameter](../web-media/Web-Media-Guides-Formats-codecs_parameter--4a168b8ecb.md).
        - `width`
          - : The width of the video.
        - `height`
          - : The height of the video.
        - `bitrate`
          - : The number of bits used to encode one second of the video file.
        - `framerate`
          - : The number of frames making up one second of video playback.

    - `audio`
      - : Configuration object for an audio media source.
        This has the following properties: <!-- AudioConfiguration in the spec -->
        - `contentType`
          - : String containing a valid audio MIME type, and (optionally) a [`codecs` parameter](../web-media/Web-Media-Guides-Formats-codecs_parameter--4a168b8ecb.md).
        - `channels`
          - : The number of channels used by the audio track.
        - `bitrate`
          - : The number of bits used to encode one second of the audio file.
        - `samplerate`
          - : The number of audio samples making up one second of the audio file.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) fulfilling with an object containing three Boolean attributes:

- `supported`
  - : `true` if the media content can be encoded at all. Otherwise, it is `false`.
- `smooth`
  - : `true` if playback of the media will be smooth (of high quality). Otherwise it is `false`.
- `powerEfficient`
  - : `true` if playback of the media will be power efficient. Otherwise, it is `false`.

Browsers will report a supported media configuration as `smooth` and `powerEfficient` until stats on this device have been recorded.
All supported audio codecs are reported to be power efficient.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the `configuration` passed to the `encodingInfo()` method is invalid, which may be for any of the following reasons:
    - the type is not video or audio,
    - the `contentType` is not a valid codec MIME type,
    - there is some other error in the media configuration passed to the method, including omitting any of the `configuration` elements.

## Examples

### Setting a media configuration

```js
// Create media configuration to be tested
const mediaConfig = {
  type: "record",
  video: {
    contentType: "video/webm;codecs=vp8.0", // valid content type
    width: 1920, // width of the video
    height: 1080, // height of the video
    bitrate: 120000, // number of bits used to encode 1s of video
    framerate: 48, // number of frames making up that 1s.
  },
};

// check support and performance
navigator.mediaCapabilities.encodingInfo(mediaConfig).then((result) => {
  console.log(
    `This configuration is ${result.supported ? "" : "not "}supported,`,
  );
  console.log(`${result.smooth ? "" : "not "}smooth, and`);
  console.log(`${result.powerEfficient ? "" : "not "}power efficient.`);
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaCapabilities/encodingInfo)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaCapabilities/encodingInfo)

## See also

- [MediaCapabilities.decodingInfo()](Web-API-MediaCapabilities-decodingInfo--a26f7112f0.md)
