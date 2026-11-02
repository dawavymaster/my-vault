---
title: 'MDN — MediaSource: isTypeSupported() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/isTypeSupported_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f23f31a1a7b21caa02bb4df2f56a87d12ee481576fdee0b7b544431c412c1384
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 291
---

# MDN — MediaSource: isTypeSupported() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Media Source API](Web-API-Media_Source_Extensions_API--66b4553092.md) · [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md) · [Media types and formats for image, audio, and video content](../web-media/Web-Media-Guides-Formats--8b53da79ac.md) · [Codecs in common media types](../web-media/Web-Media-Guides-Formats-codecs_parameter--4a168b8ecb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/isTypeSupported_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediasource/istypesupported_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediasource/istypesupported_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.MediaSource.isTypeSupported_static`

## Reference text

*[worker availability: see upstream page]*

The **`MediaSource.isTypeSupported()`** static method returns a boolean value which is `true` if the given MIME type and (optional) codec are _likely_ to be supported by the current [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent).

That is, if it can successfully create [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md) objects for that media type.
If the returned value is `false`, then the user agent is certain that it _cannot_ access media of the specified format.

## Syntax

```js-nolint
MediaSource.isTypeSupported(type)
```

### Parameters

- `type`
  - : A string specifying the MIME type of the media and (optionally) a [`codecs` parameter](../web-media/Web-Media-Guides-Formats-codecs_parameter--4a168b8ecb.md) containing a comma-separated list of the supported codecs.

### Return value

A value of `false` if the media of the given type will _not_ play.

A value of `true` is returned if the browser can _probably_ play media of the specified type.
This is _not_ a guarantee, and your code must be prepared for the possibility that the media will not play correctly if at all.

All web APIs that work with media files use a "no/maybe/probably" approach (or, in this case, "no or probably") when determining if a media type can be used.
This is because media files are complex, intricate constructs with far too many subtle variations to be absolutely certain of anything until you actually use the contents of the media.

## Examples

The following snippet is from an example written by Nick Desaulniers ([view the full demo live](https://nickdesaulniers.github.io/netfix/demo/bufferAll.html), or [download the source](https://github.com/nickdesaulniers/netfix/blob/gh-pages/demo/bufferAll.html) for further investigation). The function `getMediaSource()`, which is not defined here, returns a `MediaSource`.

```js
const assetURL = "frag_bunny.mp4";
// Need to be specific for Blink regarding codecs
// ./mp4info frag_bunny.mp4 | grep Codec
const mimeCodec = 'video/mp4; codecs="avc1.42E01E, mp4a.40.2"';
let mediaSource;

if ("MediaSource" in window && MediaSource.isTypeSupported(mimeCodec)) {
  mediaSource = getMediaSource();
  console.log(mediaSource.readyState); // closed
  video.src = URL.createObjectURL(mediaSource);
  mediaSource.addEventListener("sourceopen", sourceOpen);
} else {
  console.error("Unsupported MIME type or codec: ", mimeCodec);
}

function sourceOpen() {
  console.log(this.readyState); // open
  const sourceBuffer = mediaSource.addSourceBuffer(mimeCodec);
  fetchAB(assetURL, (buf) => {
    sourceBuffer.addEventListener("updateend", () => {
      mediaSource.endOfStream();
      video.play();
      console.log(mediaSource.readyState); // ended
    });
    sourceBuffer.appendBuffer(buf);
  });
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/isTypeSupported_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/isTypeSupported_static)

## See also

- [Media Source Extensions API](Web-API-Media_Source_Extensions_API--66b4553092.md)
- [Guide to media types and formats on the web](../web-media/Web-Media-Guides-Formats--8b53da79ac.md)
- [Codecs in common media types](../web-media/Web-Media-Guides-Formats-codecs_parameter--4a168b8ecb.md)
- [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md)
- [SourceBufferList](https://developer.mozilla.org/en-US/docs/Web/API/SourceBufferList)
