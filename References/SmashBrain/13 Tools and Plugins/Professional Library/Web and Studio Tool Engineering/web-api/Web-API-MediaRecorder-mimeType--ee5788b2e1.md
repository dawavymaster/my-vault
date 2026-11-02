---
title: 'MDN — MediaRecorder: mimeType property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/mimeType
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fca805e3bb28896e28875dbb112c106b6a863bc134ff1cb8a796e537559c2689
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 379
---

# MDN — MediaRecorder: mimeType property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [MediaDevices: getUserMedia() method](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md) · [MediaRecorder](Web-API-MediaRecorder--6c3ee6483f.md) · [Using the MediaStream Recording API](Web-API-MediaStream_Recording_API-Using_the_MediaStream_Recording--522a5469d3.md) · [Media types (MIME types)](../web-http/Web-HTTP-Guides-MIME_types--58888ec1a1.md) · [Media types and formats for image, audio, and video content](../web-media/Web-Media-Guides-Formats--8b53da79ac.md) · [Codecs in common media types](../web-media/Web-Media-Guides-Formats-codecs_parameter--4a168b8ecb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/mimeType) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediarecorder/mimetype/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediarecorder/mimetype/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.MediaRecorder.mimeType`

## Reference text

The **`mimeType`** read-only property of the [MediaRecorder](Web-API-MediaRecorder--6c3ee6483f.md) interface returns the [MIME](https://developer.mozilla.org/en-US/docs/Glossary/MIME) media type that was specified when creating the [MediaRecorder](Web-API-MediaRecorder--6c3ee6483f.md) object, or, if none was specified, which was chosen by the browser.
This is the file format of the file that would result from writing all of the recorded data to disk.

Keep in mind that not all codecs are supported by a given container; if you write media using a codec that is not supported by a given media container, the resulting file may not work reliably if at all when you try to play it back.
See our [media type and format guide](../web-media/Web-Media-Guides-Formats--8b53da79ac.md) for information about container and codec support across browsers.

> [!NOTE]
> The term "MIME type" is officially considered to be historical; these strings are now officially known as **media types**.
> MDN Web Docs content uses the terms interchangeably.

## Value

The MIME media type which describes the format of the recorded media, as a string.
This string _may_ include the [`codecs` parameter,](../web-media/Web-Media-Guides-Formats-codecs_parameter--4a168b8ecb.md) giving details about the codecs and the codec configurations used by the media recorder.

The media type strings are standardized by the Internet Assigned Numbers Authority (IANA).
For their official list of defined media type strings, see the article [Media Types](https://www.iana.org/assignments/media-types) on the IANA site.
See also [media types](../web-http/Web-HTTP-Guides-MIME_types--58888ec1a1.md) to learn more about media types and how they're used in web content and by web browsers.

## Examples

```js
if (navigator.mediaDevices) {
  console.log("getUserMedia supported.");

  const constraints = { audio: true, video: true };
  const chunks = [];

  navigator.mediaDevices
    .getUserMedia(constraints)
    .then((stream) => {
      const options = {
        audioBitsPerSecond: 128000,
        videoBitsPerSecond: 2500000,
        mimeType: "video/mp4",
      };
      const mediaRecorder = new MediaRecorder(stream, options);
      m = mediaRecorder;

      m.mimeType; // would return 'video/mp4'
      // …
    })
    .catch((error) => {
      console.error(error.message);
    });
}
```

Changing the `mimeType` in `options` to `'video/mp4; codecs="avc1.424028, mp4a.40.2"'` causes `MediaRecorder` to try to use AVC Constrained Baseline Profile Level 4 for video and AAC-LC (Low Complexity) for audio, which is good for mobile and other possible resource-constrained situations.

Assuming this configuration is acceptable to the user agent, the value returned later
by `m.mimeType` would then be
`video/mp4; codecs="avc1.424028, mp4a.40.2"`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/mimeType)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/mimeType)

## See also

- [Using the MediaStream Recording API](Web-API-MediaStream_Recording_API-Using_the_MediaStream_Recording--522a5469d3.md)
- [Codecs in common media types](../web-media/Web-Media-Guides-Formats-codecs_parameter--4a168b8ecb.md)
- [Web Dictaphone](https://mdn.github.io/dom-examples/media/web-dictaphone/): MediaRecorder + getUserMedia + Web Audio API visualization demo, by [Chris Mills](https://github.com/chrisdavidmills) ([source on GitHub](https://github.com/mdn/dom-examples/tree/main/media/web-dictaphone).)
- [simpl.info MediaStream Recording demo](https://simpl.info/mediarecorder/), by [Sam Dutton](https://github.com/samdutton).
- [MediaDevices.getUserMedia()](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md)
