---
title: MDN — MediaCapabilities
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaCapabilities
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 50b66f80f85e2c7c2d1a13fb0ac80c71a64e1376cf0d832bfcd24241ab99d413
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 188
---

# MDN — MediaCapabilities

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) · [HTMLMediaElement: canPlayType() method](Web-API-HTMLMediaElement-canPlayType--b37bc35454.md) · [MediaCapabilities: decodingInfo() method](Web-API-MediaCapabilities-decodingInfo--a26f7112f0.md) · [MediaCapabilities: encodingInfo() method](Web-API-MediaCapabilities-encodingInfo--a5eaf04dd2.md) · [MediaSource](Web-API-MediaSource--4eaee48aa6.md) · [MediaSource: isTypeSupported() static method](Web-API-MediaSource-isTypeSupported_static--6165608d16.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaCapabilities) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediacapabilities/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediacapabilities/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.MediaCapabilities`

## Reference text

*[worker availability: see upstream page]*

The **`MediaCapabilities`** interface of the [Media Capabilities API](Web-API-Media_Capabilities_API--05799603ea.md) provides information about the decoding abilities of the device, system and browser. The API can be used to query the browser about the decoding abilities of the device based on codecs, profile, resolution, and bitrates. The information can be used to serve optimal media streams to the user and determine if playback should be smooth and power efficient.

The information is accessed through the **`mediaCapabilities`** property of the [Navigator](Web-API-Navigator--b2cd0cceb8.md) and [WorkerNavigator](Web-API-WorkerNavigator--25bfc519f1.md) interface.

## Instance methods

- [MediaCapabilities.encodingInfo()](Web-API-MediaCapabilities-encodingInfo--a5eaf04dd2.md)
  - : When passed a valid media configuration, it returns a promise with information as to whether the media type is supported, and whether encoding such media would be smooth and power efficient.
- [MediaCapabilities.decodingInfo()](Web-API-MediaCapabilities-decodingInfo--a26f7112f0.md)
  - : When passed a valid media configuration, it returns a promise with information as to whether the media type is supported, and whether decoding such media would be smooth and power efficient.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaCapabilities)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaCapabilities)

## See also

- [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md)'s method [canPlayType()](Web-API-HTMLMediaElement-canPlayType--b37bc35454.md)
- [MediaSource](Web-API-MediaSource--4eaee48aa6.md)'s method [isTypeSupported()](Web-API-MediaSource-isTypeSupported_static--6165608d16.md)
- [Navigator](Web-API-Navigator--b2cd0cceb8.md) interface
