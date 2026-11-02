---
title: MDN — Base64
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Base64
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d2005110736fb602d2aafda5422b752a90e292406702f07d5e8ddaaaec606423
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 758
---

# MDN — Base64

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Algorithm](Glossary-Algorithm--1bd47eecf6.md) · [Window: atob() method](../web-api/Web-API-Window-atob--aa46c4f725.md) · [Window: btoa() method](../web-api/Web-API-Window-btoa--6b5eb661d6.md) · [WorkerGlobalScope: btoa() method](../web-api/Web-API-WorkerGlobalScope-btoa--a9fbc99c2e.md) · [Uint8Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md) · [Uint8Array.fromBase64()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8Array-fromBase64--357aead6b4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Base64) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/base64/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/base64/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

**Base64** is a group of similar [binary-to-text encoding](https://en.wikipedia.org/wiki/Binary-to-text_encoding) schemes that represent binary data in an [ASCII](https://developer.mozilla.org/en-US/docs/Glossary/ASCII) string format by transforming it into a radix-64 representation. The term _Base64_ originates from a specific [MIME content transfer encoding](https://en.wikipedia.org/wiki/MIME#Content-Transfer-Encoding).

Base64 encoding schemes are commonly used to encode binary data for storage or transfer over media that can only deal with ASCII text (or some superset of ASCII that still falls short of accepting arbitrary binary data). This ensures that the data remains intact without modification during transport. Common applications of Base64 include:

- Email via [MIME](https://en.wikipedia.org/wiki/MIME)
- Storing complex data in [XML](https://developer.mozilla.org/en-US/docs/Web/XML)
- Encoding binary data so that it can be included in a [`data:` URL](../web-uri/Web-URI-Reference-Schemes-data--70936cbe8a.md)

## Base64 characters

When the term "Base64" is used on its own to refer to a specific [algorithm](Glossary-Algorithm--1bd47eecf6.md), it typically refers to the version of Base64 outlined in [RFC 4648](https://www.rfc-editor.org/rfc/rfc4648.html), which uses the following alphabet to represent the radix-64 digits, alongside `=` as a padding character:

```plain
ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/
```

## URL and filename safe Base64

A common variant of this definition allows only characters that are safe to use in filenames and [URL](https://developer.mozilla.org/en-US/docs/Glossary/URL) values.
This version, defined in [RFC 4648](https://www.rfc-editor.org/rfc/rfc4648.html), omits the padding and replaces `+` and `/` with `-` and `_`.

You don't need this encoding if you are not putting the data in a path segment or query parameter — for example, [data URLs](../web-uri/Web-URI-Reference-Schemes-data--70936cbe8a.md) have neither and can use the standard Base64 encoding.

## Encoded size increase

Each Base64 digit represents 6 bits of data (64 = 2<sup>6</sup>). So, three 8-bit bytes of the input string/binary file (3×8 bits = 24 bits) can be represented by four 6-bit Base64 digits (4×6 = 24 bits).

This means that the Base64 version of a string or file is typically roughly a third larger than its source (the exact size increase depends on various factors, such as the absolute length of the string, its length modulo 3, and whether padding characters are used).

## Last chunk

The base64 string can be partitioned into chunks of 4 characters, where the last chunk may have fewer than 4 characters. The last chunk may be padded with `=` characters so it's exactly 4 characters long. Excluding padding characters, the last chunk may be one of the following:

- 2 characters: encodes 12 bits representing 1 byte (8 bits) of data
- 3 characters: encodes 18 bits representing 2 bytes (16 bits) of data
- 4 characters: encodes 24 bits representing 3 bytes (24 bits) of data

In the first two cases, the characters may have 4 or 2 extra trailing bits that don't represent any data. In this case, [RFC 4648](https://datatracker.ietf.org/doc/html/rfc4648#section-3.5) requires encoders to set these bits to zero and decoders to optionally throw an error if they are not zero. For example, if the encoded data is a single byte `0b01010101`, then it needs two characters `0b010101` (`V`) and `0b010000` (`Q`), where the second character has 4 trailing bits set to zero. Decoding `VR==` (where the second character represents `0b010001`) technically results in the same byte `0b01010101`, but the decoder may throw an error due to the trailing bits not being zero.

## JavaScript support

The [Uint8Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md) class provides the [Uint8Array.fromBase64()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8Array-fromBase64--357aead6b4.md), [Uint8Array.prototype.toBase64()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array/prototype/toBase64), and [Uint8Array.prototype.setFromBase64()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array/prototype/setFromBase64) methods for conversion to/from base64 strings.

Browsers also natively provide two JavaScript functions for decoding and encoding Base64 strings:

- [Window.btoa()](../web-api/Web-API-Window-btoa--6b5eb661d6.md) (also [available in workers](../web-api/Web-API-WorkerGlobalScope-btoa--a9fbc99c2e.md)): creates a Base64-encoded ASCII string from a string of binary data ("btoa" should be read as "binary to ASCII").
- [Window.atob()](../web-api/Web-API-Window-atob--aa46c4f725.md) (also [available in workers](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/atob)): decodes a Base64-encoded string ("atob" should be read as "ASCII to binary").

> [!NOTE]
> Base64 is a binary encoding rather than a text encoding, but `btoa` and `atob` were added to the web platform before it supported binary data types. As a result, the two functions use strings to represent binary data, with the [code point](https://developer.mozilla.org/en-US/docs/Glossary/code%20point) of each character representing the value of each byte. This has led to a common misconception that `btoa` can be used to encode arbitrary text data — for example, creating a Base64 `data:` URL of a text or HTML document.
>
> However, the byte-to-code-point correspondence only reliably holds true for code points up to `0x7f`. Furthermore, code points over `0xff` will cause `btoa` to throw an error due to exceeding the maximum value for 1 byte. The [Window.btoa()](../web-api/Web-API-Window-btoa--6b5eb661d6.md) "[Unicode strings](../web-api/Web-API-Window-btoa--6b5eb661d6.md)" section details how to work around this limitation when encoding arbitrary Unicode text.

## See Also

- JavaScript APIs:
  - [Window.atob()](../web-api/Web-API-Window-atob--aa46c4f725.md) (also [available in workers](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/atob))
  - [Window.btoa()](../web-api/Web-API-Window-btoa--6b5eb661d6.md) (also [available in workers](../web-api/Web-API-WorkerGlobalScope-btoa--a9fbc99c2e.md))
  - [Uint8Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md)
- [Data URLs](../web-uri/Web-URI-Reference-Schemes-data--70936cbe8a.md)
- [Base64](https://en.wikipedia.org/wiki/Base64) on Wikipedia
- Base64 Algorithm described in [RFC 4648](https://datatracker.ietf.org/doc/html/rfc4648)
