---
title: 'MDN — HTMLMediaElement: canPlayType() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/canPlayType
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0dfab78e450f81d1a16c54abee38fd82734c5f40bf3dc8bfbd24d4dd5d88aa77
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 187
---

# MDN — HTMLMediaElement: canPlayType() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) · [MediaCapabilities](Web-API-MediaCapabilities--3844645eb5.md) · [Media types (MIME types)](../web-http/Web-HTTP-Guides-MIME_types--58888ec1a1.md) · [Media types and formats for image, audio, and video content](../web-media/Web-Media-Guides-Formats--8b53da79ac.md) · [Handling media support issues in web content](../web-media/Web-Media-Guides-Formats-Support_issues--262faeab6a.md) · [Codecs in common media types](../web-media/Web-Media-Guides-Formats-codecs_parameter--4a168b8ecb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/canPlayType) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmediaelement/canplaytype/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmediaelement/canplaytype/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.HTMLMediaElement.canPlayType`

## Reference text

The [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) method **`canPlayType()`** reports how likely it is that the current browser will be able to play media of a given [MIME type](../web-http/Web-HTTP-Guides-MIME_types--58888ec1a1.md).

## Syntax

```js-nolint
canPlayType(type)
```

### Parameters

- `type`
  - : A string specifying the [MIME type](../web-http/Web-HTTP-Guides-MIME_types--58888ec1a1.md) of the media and (optionally) a [`codecs` parameter](../web-media/Web-Media-Guides-Formats-codecs_parameter--4a168b8ecb.md) containing a comma-separated list of the supported codecs.

### Return value

A string indicating how likely it is that the media can be played.
The string will be one of the following values:

- `""` (empty string)
  - : The media cannot be played on the current device.
- `probably`
  - : The media is probably playable on this device.
- `maybe`
  - : There is not enough information to determine whether the media can play (until playback is actually attempted).

## Examples

```js
let obj = document.createElement("video");
console.log(obj.canPlayType("video/mp4")); // "maybe"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/canPlayType)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/canPlayType)

## See also

- [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md): Interface used to define the `HTMLMediaElement.canPlayType()` method
- [MediaCapabilities](Web-API-MediaCapabilities--3844645eb5.md)
- [Handling media support issues in web content](../web-media/Web-Media-Guides-Formats-Support_issues--262faeab6a.md)
- [Media type and format guide](../web-media/Web-Media-Guides-Formats--8b53da79ac.md)
- [Codecs in common media types](../web-media/Web-Media-Guides-Formats-codecs_parameter--4a168b8ecb.md)
