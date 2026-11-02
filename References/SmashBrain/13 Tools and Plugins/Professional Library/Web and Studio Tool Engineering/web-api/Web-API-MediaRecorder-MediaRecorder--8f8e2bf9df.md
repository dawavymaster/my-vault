---
title: 'MDN — MediaRecorder: MediaRecorder() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/MediaRecorder
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 41ece520edf758dd38a6a143dc8bae15158022e09860360f8141c1f288f36a54
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 543
---

# MDN — MediaRecorder: MediaRecorder() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [MediaDevices: getUserMedia() method](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md) · [MediaRecorder](Web-API-MediaRecorder--6c3ee6483f.md) · [MediaStream](Web-API-MediaStream--61019d13ad.md) · [Using the MediaStream Recording API](Web-API-MediaStream_Recording_API-Using_the_MediaStream_Recording--522a5469d3.md) · [`<audio>` HTML embed audio element](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/MediaRecorder) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediarecorder/mediarecorder/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediarecorder/mediarecorder/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.MediaRecorder.MediaRecorder`

## Reference text

The **`MediaRecorder()`** constructor creates a new [MediaRecorder](Web-API-MediaRecorder--6c3ee6483f.md) object that will record a specified [MediaStream](Web-API-MediaStream--61019d13ad.md).

The object can optionally be configured to record using a specific media container (file type), and, further, can specify the exact codec and codec configuration(s) to use by specifying [the `codecs` parameter](../web-media/Web-Media-Guides-Formats-codecs_parameter--4a168b8ecb.md).

## Syntax

```js-nolint
new MediaRecorder(stream)
new MediaRecorder(stream, options)
```

### Parameters

- `stream`
  - : The [MediaStream](Web-API-MediaStream--61019d13ad.md) that will be recorded.
    This source media can come from a stream created using [navigator.mediaDevices.getUserMedia()](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md) or from an [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md), [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) or [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element.
- `options` *[optional]*
  - : A dictionary object that can contain the following properties:
    - `mimeType` *[optional]*
      - : A MIME type specifying the format for the resulting media; you may specify the container format (the browser will select its preferred codecs for audio and/or video), or you may [use the `codecs` parameter](../web-media/Web-Media-Guides-Formats-codecs_parameter--4a168b8ecb.md) and/or the `profiles` parameter to provide detailed information about which codecs to use and how to configure them.
        Applications can check in advance if a `mimeType` is supported by the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) by calling [MediaRecorder.isTypeSupported()](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/isTypeSupported_static).
        Defaults to an empty string.
    - `audioBitsPerSecond` *[optional]*
      - : The chosen bitrate for the audio component of the media.
    - `videoBitsPerSecond` *[optional]*
      - : The chosen bitrate for the video component of the media.
    - `bitsPerSecond` *[optional]*
      - : The chosen bitrate for the audio and video components of the media.
        This can be specified instead of the above two properties.
        If this is specified along with one or the other of the above properties, this will be used for the one that isn't specified.
    - `audioBitrateMode` *[optional]*
      - : The bitrate mode that should be used to encode the audio.
        Can be `constant`, which indicates that the recorder should encode at a constant bitrate, or `variable`, which indicates that the recorder should encode using a variable bitrate, thus allowing more space to be used for complex signals and less space for less-complex signals.
        Defaults to `variable`.
    - `videoKeyFrameIntervalDuration` *[optional]*
      - : The nominal interval in time between key frames in the encoded video stream.
        The [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) controls key-frame generation based on this option and the `videoKeyFrameIntervalCount` option.
    - `videoKeyFrameIntervalCount` *[optional]*
      - : The interval in number of frames between key frames in the encoded video stream.
        The [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) controls key-frame generation considering this option as well as `videoKeyFrameIntervalDuration` option.

    > [!NOTE]
    > If bits per second values are not specified for video and/or audio, the default adopted for video is 2.5Mbps or 10 Mbps, depending on the browser.
    > The audio default is adaptive, depending upon the sample rate and the number of channels.

    > [!NOTE]
    > Video resolution, frame rate and similar settings are specified as constraints when calling [getUserMedia()](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md), not here in the MediaStream Recording API.

### Exceptions

- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the specified MIME type is not supported by the user agent.

## Examples

This example shows how to create a media recorder for a specified stream, whose audio bit rate is set to 128 Kbit/sec and whose video bit rate is set to 2.5 Mbit/sec.
The recorded media data will be stored in an MP4 wrapper (so if you gather the chunks of media data and save them to disk, they will be in an MP4 file).

```js
if (navigator.mediaDevices.getUserMedia) {
  const constraints = { audio: true, video: true };
  const chunks = [];

  const onSuccess = (stream) => {
    const options = {
      audioBitsPerSecond: 128000,
      videoBitsPerSecond: 2500000,
      mimeType: "video/mp4",
    };
    const mediaRecorder = new MediaRecorder(stream, options);
    m = mediaRecorder;

    // …
  };
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/MediaRecorder)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/MediaRecorder)

## See also

- [Using the MediaStream Recording API](Web-API-MediaStream_Recording_API-Using_the_MediaStream_Recording--522a5469d3.md)
- [Web Dictaphone](https://mdn.github.io/dom-examples/media/web-dictaphone/): MediaRecorder +
  getUserMedia + Web Audio API visualization demo, by [Chris Mills](https://github.com/chrisdavidmills) ([source on GitHub](https://github.com/mdn/dom-examples/tree/main/media/web-dictaphone).)
- [simpl.info MediaStream Recording demo](https://simpl.info/mediarecorder/), by [Sam Dutton](https://github.com/samdutton).
- [MediaDevices.getUserMedia](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md)
- [MediaRecorder Video Bitrates](https://blog.addpipe.com/mediarecorder-video-bitrates/)
