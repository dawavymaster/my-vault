---
title: MDN — Media Capabilities API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Media_Capabilities_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2127808c6407b28de852b4c56c83251eaa60be41c55e822a9f42f0a0c5f768b3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 356
---

# MDN — Media Capabilities API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) · [HTMLMediaElement: canPlayType() method](Web-API-HTMLMediaElement-canPlayType--b37bc35454.md) · [MediaCapabilities](Web-API-MediaCapabilities--3844645eb5.md) · [MediaCapabilities: decodingInfo() method](Web-API-MediaCapabilities-decodingInfo--a26f7112f0.md) · [MediaCapabilities: encodingInfo() method](Web-API-MediaCapabilities-encodingInfo--a5eaf04dd2.md) · [MediaSource](Web-API-MediaSource--4eaee48aa6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Media_Capabilities_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/media_capabilities_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/media_capabilities_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.MediaCapabilities`

## Reference text

[MDN DefaultAPISidebar — Media Capabilities API](https://developer.mozilla.org/en-US/docs/Web/API/Media_Capabilities_API)*[worker availability: see upstream page]*

The **Media Capabilities API** allows developers to determine decoding and encoding abilities of the device, exposing information such as whether media is supported and whether playback should be smooth and power efficient.

## Concepts

There are a myriad of video and audio codecs. Different browsers support different media types and new media types are always being developed. With the Media Capabilities API, developers can ensure each user is getting the best bitrate and storage savings for their browser, device, and OS capabilities.

Whether a device uses hardware or software decoding impacts how smooth and power efficient the video decoding is and how efficient the playback will be. The Media Capabilities API enables developers to determine which codecs are supported and how performant a media file will be both in terms of smoothness and power efficiency.

The Media Capabilities API provide more powerful features than other APIs such as [MediaRecorder.isTypeSupported()](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/isTypeSupported_static) or [HTMLMediaElement.canPlayType()](Web-API-HTMLMediaElement-canPlayType--b37bc35454.md), which only address general browser support, not performance.

To test support, smoothness, and power efficiency for encoding and decoding video or audio content, you use the [MediaCapabilities](Web-API-MediaCapabilities--3844645eb5.md) interface's [encodingInfo()](Web-API-MediaCapabilities-encodingInfo--a5eaf04dd2.md) and [decodingInfo()](Web-API-MediaCapabilities-decodingInfo--a26f7112f0.md) methods.

## Interfaces

- [MediaCapabilities](Web-API-MediaCapabilities--3844645eb5.md)
  - : Provides information about the decoding abilities of the device, system and browser based on codecs, profile, resolution, and bitrates. The information can be used to serve optimal media streams to the user and determine if playback should be smooth and power efficient.

### Extensions to other interfaces

- [Navigator.mediaCapabilities](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/mediaCapabilities) *[read-only]*
  - : A [MediaCapabilities](Web-API-MediaCapabilities--3844645eb5.md) object that can expose information about the decoding and encoding capabilities for a given media format and output capabilities.
- [WorkerNavigator.mediaCapabilities](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/mediaCapabilities) *[read-only]*
  - : A [MediaCapabilities](Web-API-MediaCapabilities--3844645eb5.md) object that can expose information about the decoding and encoding capabilities for a given media format and output capabilities.

## Examples

### Detect audio file support and expected performance

This example defines an audio configuration then checks to see if the user agent supports decoding that media configuration, and whether it will perform well in terms of smoothness and power efficiency.

```js
if ("mediaCapabilities" in navigator) {
  const audioFileConfiguration = {
    type: "file",
    audio: {
      contentType: "audio/mp3",
      channels: 2,
      bitrate: 132700,
      samplerate: 5200,
    },
  };

  navigator.mediaCapabilities
    .decodingInfo(audioFileConfiguration)
    .then((result) => {
      console.log(
        `This configuration is ${result.supported ? "" : "not "}supported,`,
      );
      console.log(`${result.smooth ? "" : "not "}smooth, and`);
      console.log(`${result.powerEfficient ? "" : "not "}power efficient.`);
    })
    .catch(() => {
      console.log(`decodingInfo error: ${contentType}`);
    });
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Media_Capabilities_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Media_Capabilities_API)

## See also

- [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md)'s method [canPlayType()](Web-API-HTMLMediaElement-canPlayType--b37bc35454.md)
- [MediaSource](Web-API-MediaSource--4eaee48aa6.md)'s method [isTypeSupported()](Web-API-MediaSource-isTypeSupported_static--6165608d16.md)
- [Using the Media Capabilities API](Web-API-Media_Capabilities_API-Using_the_Media_Capabilities_API--11ff997116.md)
