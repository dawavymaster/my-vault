---
title: 'MDN — PerformanceResourceTiming: contentEncoding property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PerformanceResourceTiming/contentEncoding
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5a52fde69784dc8ed489af71e218a1a82ff7f4421e2720817687c171d638e88d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 324
upstream_status:
- experimental
---

# MDN — PerformanceResourceTiming: contentEncoding property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Performance: getEntriesByType() method](Web-API-Performance-getEntriesByType--efaadc9085.md) · [PerformanceObserver: PerformanceObserver() constructor](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md) · [PerformanceResourceTiming](Web-API-PerformanceResourceTiming--638db8f563.md) · [Compression Dictionary Transport](../web-http/Web-HTTP-Guides-Compression_dictionary_transport--58551ba380.md) · [Content-Encoding header](../web-http/Web-HTTP-Reference-Headers-Content-Encoding--943fa9c90b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceResourceTiming/contentEncoding) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performanceresourcetiming/contentencoding/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performanceresourcetiming/contentencoding/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.PerformanceResourceTiming.contentEncoding`

## Reference text

*[worker availability: see upstream page]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceResourceTiming/contentEncoding)

The **`contentEncoding`** read-only property of the [PerformanceResourceTiming](Web-API-PerformanceResourceTiming--638db8f563.md) interface is a string indicating the content encoding of the fetched resource.

The content type is extracted from the [Content-Encoding](../web-http/Web-HTTP-Reference-Headers-Content-Encoding--943fa9c90b.md) HTTP header sent in the resource's fetch response.

## Value

A string indicating the content-encoding of the content.
This may be one of the following values:

- `gzip`
  - : A format using the [Lempel-Ziv coding](https://en.wikipedia.org/wiki/LZ77_and_LZ78#LZ77) (LZ77), with a 32-bit CRC.
    This is the original format of the UNIX _gzip_ program.
    The HTTP/1.1 standard also recommends that the servers supporting this content-encoding should recognize `x-gzip` as an alias, for compatibility purposes.
- `compress`
  - : A format using the [Lempel-Ziv-Welch](https://en.wikipedia.org/wiki/LZW) (LZW) algorithm.
    The value name was taken from the UNIX _compress_ program, which implemented this algorithm.
    Like the compress program, which has disappeared from most UNIX distributions, this content-encoding is not used by many browsers today, partly because of a patent issue (it expired in 2003).
- `deflate`
  - : Using the [zlib](https://en.wikipedia.org/wiki/Zlib) structure (defined in [RFC 1950](https://www.rfc-editor.org/rfc/rfc1950.html)) with the [deflate](https://en.wikipedia.org/wiki/Deflate) compression algorithm (defined in [RFC 1951](https://www.rfc-editor.org/rfc/rfc1951.html)).
- `br`
  - : A format using the [Brotli](https://developer.mozilla.org/en-US/docs/Glossary/Brotli%20compression) algorithm structure (defined in [RFC 7932](https://www.rfc-editor.org/rfc/rfc7932.html)).
- `zstd`
  - : A format using the [Zstandard](https://developer.mozilla.org/en-US/docs/Glossary/Zstandard%20compression) algorithm structure (defined in [RFC 8878](https://www.rfc-editor.org/rfc/rfc8878.html)).
- `dcb` *[experimental]*
  - : A format that uses the [Dictionary-Compressed Brotli algorithm](https://datatracker.ietf.org/doc/html/draft-ietf-httpbis-compression-dictionary#name-dictionary-compressed-brotl). See [Compression Dictionary Transport](../web-http/Web-HTTP-Guides-Compression_dictionary_transport--58551ba380.md).
- `dcz` *[experimental]*
  - : A format that uses the [Dictionary-Compressed Zstandard algorithm](https://datatracker.ietf.org/doc/html/draft-ietf-httpbis-compression-dictionary#name-dictionary-compressed-zstan). See [Compression Dictionary Transport](../web-http/Web-HTTP-Guides-Compression_dictionary_transport--58551ba380.md).

## Examples

### Filtering resources

The `contentEncoding` property can be used to get specific resource timing entries only; for example, only those related to [Compression Dictionary Transport](../web-http/Web-HTTP-Guides-Compression_dictionary_transport--58551ba380.md).

The following example uses a [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md) to notify of new `resource` performance entries as they are recorded in the browser's performance timeline.
The `buffered` option is used for accessing entries from before the observer creation.

```js
const observer = new PerformanceObserver((list) => {
  const dictionaryCompressedResources = list
    .getEntries()
    .filter(
      (entry) =>
        entry.contentEncoding === "dcb" || entry.contentEncoding === "dcz",
    );
  console.log(dictionaryCompressedResources);
});

observer.observe({ type: "resource", buffered: true });
```

The following example uses [Performance.getEntriesByType()](Web-API-Performance-getEntriesByType--efaadc9085.md), which only shows `resource` performance entries present in the browser's performance timeline at the time you call the method.

```js
const dictionaryCompressedResources = performance
  .getEntriesByType("resource")
  .filter(
    (entry) =>
      entry.contentEncoding === "dcb" || entry.contentEncoding === "dcz",
  );
console.log(dictionaryCompressedResources);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceResourceTiming/contentEncoding)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceResourceTiming/contentEncoding)
