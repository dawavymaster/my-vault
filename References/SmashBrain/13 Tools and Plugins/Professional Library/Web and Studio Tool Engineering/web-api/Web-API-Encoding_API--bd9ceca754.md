---
title: MDN — Encoding API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Encoding_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 392d68f9fcabfec21b687918ecc7f04335e8fe4f87e5801f77e33046188762c7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 258
---

# MDN — Encoding API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Encoding API Encodings](Web-API-Encoding_API-Encodings--84615b9bae.md) · [Streams API](Web-API-Streams_API--78e05f2d60.md) · [TextDecoder](Web-API-TextDecoder--9deba5742e.md) · [TextDecoderStream: TextDecoderStream() constructor](Web-API-TextDecoderStream-TextDecoderStream--898d446e96.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Encoding_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/encoding_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/encoding_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `['api.TextDecoder', 'api.TextEncoder', 'api.TextEncoderStream', 'api.TextDecoderStream']`
- spec-urls: `https://encoding.spec.whatwg.org/`

## Reference text

[MDN DefaultAPISidebar — Encoding API](https://developer.mozilla.org/en-US/docs/Web/API/Encoding_API)*[worker availability: see upstream page]*

The **Encoding API** enables web developers to work with text that is represented in [character encodings](https://developer.mozilla.org/en-US/docs/Glossary/character%20encoding) systems other than the encoding used internally by JavaScript strings. In particular, it enables developers to convert text between JavaScript strings and the [UTF-8](https://developer.mozilla.org/en-US/docs/Glossary/UTF-8) encoding that is used for most documents on the web.

It provides two mechanisms:

- **Encoding**: taking a JavaScript string and converting it into an array of bytes representing the [UTF-8](https://developer.mozilla.org/en-US/docs/Glossary/UTF-8) encoding of the string.
- **Decoding**: taking an array of bytes representing a particular character encoding of some text, and converting it into a JavaScript string.

Note that these operations are asymmetrical: encoding only encodes to UTF-8, while decoding can decode UTF-8 but also [many legacy encoding systems](Web-API-Encoding_API-Encodings--84615b9bae.md).

The API provides synchronous interfaces for encoding and decoding, and also [stream-based](Web-API-Streams_API--78e05f2d60.md) encoders and decoders, which could be used to, for example, decode text as it arrives over a network connection.

## Interfaces

- [TextDecoder](Web-API-TextDecoder--9deba5742e.md)
  - : A decoder to convert a byte array containing a particular encoding into a JavaScript string.
- [TextDecoderStream](Web-API-TextDecoderStream-TextDecoderStream--898d446e96.md)
  - : A decoder to convert a byte stream containing a particular encoding into a stream of JavaScript strings.
- [TextEncoder](https://developer.mozilla.org/en-US/docs/Web/API/TextEncoder)
  - : An encoder to convert a JavaScript string into an array of bytes representing the UTF-8 encoding of the string.
- [TextEncoderStream](https://developer.mozilla.org/en-US/docs/Web/API/TextEncoderStream)
  - : An encoder to convert a stream of JavaScript strings into a stream of bytes representing the UTF-8 encoding of the strings.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Encoding_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Encoding_API)

## See also

- [Encoding API Encodings](Web-API-Encoding_API-Encodings--84615b9bae.md) - Encodings that must be supported for decoding text.
