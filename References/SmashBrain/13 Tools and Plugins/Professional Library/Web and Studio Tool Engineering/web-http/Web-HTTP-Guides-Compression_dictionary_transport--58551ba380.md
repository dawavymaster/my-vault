---
title: MDN — Compression Dictionary Transport
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Compression_dictionary_transport
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 53541e2beb1c65a610bcbf595093d2dba4b5846d30c18ed90d44effa23466576
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1770
upstream_status:
- experimental
---

# MDN — Compression Dictionary Transport

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [URL Pattern API](../web-api/Web-API-URL_Pattern_API--3c748c76df.md) · [`crossorigin` HTML attribute](../web-html/Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md) · [`rel` HTML attribute](../web-html/Web-HTML-Reference-Attributes-rel--a25936ab9e.md) · [`<link>` HTML external resource link element](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) · [`<script>` HTML script element](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) · [Cross-Origin Resource Sharing (CORS)](Web-HTTP-Guides-CORS--171fb169f5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Compression_dictionary_transport) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/guides/compression_dictionary_transport/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/guides/compression_dictionary_transport/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`
- browser-compat: `['html.elements.link.rel.compression-dictionary', 'http.headers.Accept-Encoding.dcb', 'http.headers.Accept-Encoding.dcz', 'http.headers.Available-Dictionary', 'http.headers.Content-Encoding.dcb', 'http.headers.Content-Encoding.dcz', 'http.headers.Dictionary-ID', 'http.headers.Use-As-Dictionary']`
- spec-urls: `https://www.rfc-editor.org/info/rfc9842/`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Compression_dictionary_transport)

**Compression Dictionary Transport** is a way of using a shared compression dictionary to dramatically reduce the transport size of HTTP responses.

## Overview

Compression algorithms are used in HTTP to reduce the size of resources downloaded over the network, reducing bandwidth cost and the time taken to load pages. Lossless HTTP compression algorithms work by finding redundancy in the source: for example, places where text like the string `"function"` is repeated. They then include just one copy of the redundant string, and replace occurrences of it in the resource with references to that copy. Since the references are shorter than the string, the compressed version is shorter.

> [!NOTE]
> A previous attempt at this technology was called SDCH (Shared Dictionary Compression for HTTP) but was never widely supported and was removed in 2017. Compression Dictionary Transport is a better-specified and more robust implementation with broader industry consensus.

For example, take this JavaScript:

```js
function a() {
  console.log("Hello World!");
}

function b() {
  console.log("I am here");
}
```

This could be compressed by replacing repeated strings with references to a previous location and number of characters, like this:

```plain
function a() {
  console.log("Hello World!");
}

[0:9]b[10:20]I am here[42:46]
```

In this example, `[0:9]` refers to copying the 9 characters starting at character 0. Note that this is a simplified example to demonstrate the concept; the actual algorithms are more complex.

Clients can then reverse the compression after download to recreate the original, uncompressed resource.

### Compression dictionaries

Algorithms like [Brotli compression](https://developer.mozilla.org/en-US/docs/Glossary/Brotli%20compression) and [Zstandard compression](https://developer.mozilla.org/en-US/docs/Glossary/Zstandard%20compression) achieve even greater efficiency by allowing the use of dictionaries of commonly encountered strings, so you don't need any copies of them in the compressed resource. These algorithms ship with a predefined default dictionary that is used when compressing HTTP responses.

Compression Dictionary Transport builds on this by enabling you to provide your own dictionary, which is especially applicable to a particular set of resources. The compression algorithm can then reference it as a source of bytes when compressing and decompressing the resource.

Assuming the references from the previous example are included in that common dictionary, this could be further reduced to this:

```plain
[d0:9]a[d10:20]Hello World![d42:46]
[d0:9]b[d10:20]I am here[d42:46]
```

The dictionary can be a separate resource that is only required for Compression Dictionary Transport, or a resource that the website needs anyway.

For example, suppose your website uses a JavaScript library. You would typically load a specific version of the library, and might include the version name in the name of the library, like `<script src="my-library.v1.js">`. When the browser loads your page, it will fetch a copy of the library as a subresource.

If you then update to v2 of the library, most of the library's code will probably be the same. Sites can therefore greatly reduce the size of the download for `my-library.v2.js` by telling the browser to use `my-library.v1.js` as a compression dictionary for `my-library.v2.js`. All strings that are common between v1 and v2 don't need to be included in the download for v2, because the browser already has them. Most of the download size of `my-library.v2.js` is then just the delta between the two versions.

Compression Dictionary Transport can achieve an order of magnitude more compression than compression using a default built-in dictionary: see [Compression dictionary transport examples](https://github.com/WICG/compression-dictionary-transport/blob/main/examples.md) for some real-life results.

## Dictionary format

A compression dictionary doesn't follow any specific format, nor does it have a specific [MIME type](https://developer.mozilla.org/en-US/docs/Glossary/MIME%20type). They are regular files.

Previous versions of files typically have lots of similar content, which is why they make excellent dictionaries.
Using a previous version of a file as a dictionary allows the compression algorithm to efficiently reference all the unchanged content, and capture the relatively small differences in the new version. This approach is called delta compression.

Another approach is to list common strings (for example, your HTML templates) together in a new `dictionary.txt` file so it can be used to compress HTML pages on the website. You can optimize this further using specialized tooling, for example [Brotli's dictionary generator](https://github.com/google/brotli/blob/master/research/dictionary_generator.cc), which reduces dictionaries to their minimum size with minimal overlap.

Dictionaries can also compress binary formats effectively. For example, [WASM](../webassembly/WebAssembly--3cc64514d3.md) binary files are large resources that can also benefit from delta compression.

## Existing resource as a dictionary

To use a resource as a dictionary, the server should include the [Use-As-Dictionary](Web-HTTP-Reference-Headers-Use-As-Dictionary--5eb7c42b8f.md) header in the response that provides the resource:

```http
Use-As-Dictionary: match="/js/app.*.js"
```

The value of this header indicates the resources that can use this resource as a dictionary: in this case, that includes any resources whose URLs match the given [pattern](../web-api/Web-API-URL_Pattern_API--3c748c76df.md).

When a resource is later requested that matches the given pattern (for example, `app.v2.js`), the request will include a SHA-256 hash of the available dictionary in the [Available-Dictionary](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Available-Dictionary) header, along with `dcb` and/or `dcz` values in the [Accept-Encoding](Web-HTTP-Reference-Headers-Accept-Encoding--1afaa705e2.md) header (for delta compression using Brotli or ZStandard as appropriate):

```http
Accept-Encoding: gzip, br, zstd, dcb, dcz
Available-Dictionary: :pZGm1Av0IEBKARczz7exkNYsZb8LzaMrV7J32a2fFG4=:
```

The server can then respond with an appropriately encoded response with the chosen content encoding given in the [Content-Encoding](Web-HTTP-Reference-Headers-Content-Encoding--943fa9c90b.md) header:

```http
Content-Encoding: dcb
```

If the response is cacheable, it must include a [Vary](Web-HTTP-Reference-Headers-Vary--c428ade074.md) header to prevent caches from serving dictionary-compressed resources to clients that don't support them or serving the response compressed with the wrong dictionary:

```http
Vary: accept-encoding, available-dictionary
```

An optional `id` can also be provided in the [Use-As-Dictionary](Web-HTTP-Reference-Headers-Use-As-Dictionary--5eb7c42b8f.md) header to allow the server to more easily find the dictionary file if they do not store the dictionary by the hash:

```http
Use-As-Dictionary: match="/js/app.*.js", id="dictionary-12345"
```

If this is provided, the value will be sent in future requests in the [Dictionary-ID](Web-HTTP-Reference-Headers-Dictionary-ID--d3bc116ea4.md) header:

```http
Accept-Encoding: gzip, br, zstd, dcb, dcz
Available-Dictionary: :pZGm1Av0IEBKARczz7exkNYsZb8LzaMrV7J32a2fFG4=:
Dictionary-ID: "dictionary-12345"
```

The server must still check the hash from the `Available-Dictionary` header — the `Dictionary-ID` is additional information for the server to identify the dictionary but does not replace the need for the `Available-Dictionary` header.

## Separate dictionary

An HTML document can also provide a compression dictionary to the browser. Such a dictionary shouldn't be a resource the browser is already downloading via an element such as a [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) tag. There are two methods to do this:

- Include a [link](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) element whose [`rel`](../web-html/Web-HTML-Reference-Attributes-rel--a25936ab9e.md) attribute is set to `compression-dictionary`:

  ```html
  <link rel="compression-dictionary" href="https://developer.mozilla.org/dictionary.dat" />
  ```

- Reference the dictionary using the [Link](Web-HTTP-Reference-Headers-Link--1933920007.md) header:

  ```http
  Link: </dictionary.dat>; rel="compression-dictionary"
  ```

The browser downloads this dictionary during idle time, and the response must include the [Use-As-Dictionary](Web-HTTP-Reference-Headers-Use-As-Dictionary--5eb7c42b8f.md) header:

```http
Use-As-Dictionary: match="/js/app.*.js"
```

From here, the process is similar to the previous example when a matching resource is requested.

## Dictionary freshness

The response that carries the [Use-As-Dictionary](Web-HTTP-Reference-Headers-Use-As-Dictionary--5eb7c42b8f.md) header also decides, through its [Cache-Control](Web-HTTP-Reference-Headers-Cache-Control--66cb2caf32.md) header, whether the browser stores the dictionary and for how long. The browser uses a stored dictionary only while that response is still [fresh](Web-HTTP-Guides-Caching--c7a858d8c2.md), or while the [`stale-while-revalidate`](Web-HTTP-Reference-Headers-Cache-Control--66cb2caf32.md) directive still allows the response to be served stale. In practice:

- Specifying [`no-store`](Web-HTTP-Reference-Headers-Cache-Control--66cb2caf32.md) prevents the browser from storing the response at all, while [`no-cache`](Web-HTTP-Reference-Headers-Cache-Control--66cb2caf32.md) allows it to be stored but requires revalidation before each reuse. Either way the browser never uses the response as a dictionary, regardless of the other directives it carries.
- Specifying `max-age=0` combined with `stale-while-revalidate=<seconds>` still lets the browser store the dictionary, which then lasts as long as the `stale-while-revalidate` window.
- Specifying [`must-revalidate`](Web-HTTP-Reference-Headers-Cache-Control--66cb2caf32.md) cancels any `stale-while-revalidate` window, so the dictionary lasts only as long as `max-age`. With `max-age=0`, the browser never stores it.
- The [`s-maxage`](Web-HTTP-Reference-Headers-Cache-Control--66cb2caf32.md) directive doesn't apply because the browser is a private cache.

HTML documents are affected more than other resources because servers often send them with `no-cache` or `max-age=0, must-revalidate` so that the browser always revalidates them. Such a document cannot offer itself as a dictionary for its next version, regardless of how the `match` pattern is written.

In such cases, the browser silently drops the dictionary. It accepts the `Use-As-Dictionary` header without an error, yet a later request that matches the pattern carries no [Available-Dictionary](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Available-Dictionary) header. Developer tools can surface this issue; for example, Chrome reports the reason in the [Issues panel](https://developer.chrome.com/docs/devtools/issues). The issue reads "The response can't be used as a dictionary because its freshness is expired", along with the name of the response that offered the dictionary.

## Creating dictionary-compressed responses

Dictionary-compressed responses can use either the Brotli or ZStandard algorithms, with two extra requirements: they must also include a magic header and embedded dictionary hash.

Dictionary-compressed resources can be dynamically created, but for static resources it can be better to create them in advance at build time. When using prior versions as dictionaries, you need to decide how many delta-compressed versions to create — for the last version only, or for the last X versions for some value of X.

Given a dictionary file named `dictionary.text` and a file to compress named `data.text`, the following Bash command will compress the file using Brotli, producing a compressed file named `data.txt.dcb`:

```bash
echo -en '\xffDCB' > data.txt.dcb && \
openssl dgst -sha256 -binary dictionary.txt >> data.txt.dcb && \
brotli --stdout -D dictionary.txt data.txt >> data.txt.dcb
```

Given the same input files, the following Bash command will compress the file using ZStandard, producing a compressed file named `data.txt.dcz`:

```bash
echo -en '\x5e\x2a\x4d\x18\x20\x00\x00\x00' > data.txt.dcz && \
openssl dgst -sha256 -binary dictionary.txt >> data.txt.dcz && \
zstd -D dictionary.txt -f -o tmp.zstd data.txt && \
cat tmp.zstd >> data.txt.dcz
```

For this to work, you need [OpenSSL](https://developer.mozilla.org/en-US/docs/Glossary/OpenSSL) installed locally as well as Brotli or ZStandard.

## Restrictions

Compression algorithms are at risk of security attacks, so there are several restrictions for Compression Dictionary Transport, including:

- Dictionaries must be same-origin with the resource using the dictionary.
- Dictionary-compressed resources must be same-origin with the document origin, or follow the [CORS](Web-HTTP-Guides-CORS--171fb169f5.md) rules, and so be requested with the [`crossorigin`](../web-html/Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md) attribute and served with an appropriate [Access-Control-Allow-Origin](Web-HTTP-Reference-Headers-Access-Control-Allow-Origin--35bf33a11b.md) header.
- Dictionaries are bound by the usual HTTP Cache partitioning and so cannot be shared between origins even if they download the same resources. The dictionary will need to be downloaded again for each origin.

Additionally, dictionaries could themselves become tracking vectors, so browsers may restrict this feature when cookies are disabled or when other extra privacy protections are enabled.

As with other resources, if a website uses the [Content-Security-Policy](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) header, the compression dictionary must be an allowed source for it to be loaded.
In particular, when loading a [separate dictionary](#separate_dictionary) using [`<link rel="compression-dictionary">`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/compression-dictionary), the `connect-src` directive (or `default-src`, if `connect-src` is not set) must allow the dictionary location.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Compression_dictionary_transport)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Compression_dictionary_transport)

## See also

- Glossary terms:
  - [Brotli compression](https://developer.mozilla.org/en-US/docs/Glossary/Brotli%20compression)
  - [Zstandard compression](https://developer.mozilla.org/en-US/docs/Glossary/Zstandard%20compression)
- [`<link rel="compression-dictionary">`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/compression-dictionary)
- [Accept-encoding](Web-HTTP-Reference-Headers-Accept-Encoding--1afaa705e2.md)
- [Content-encoding](Web-HTTP-Reference-Headers-Content-Encoding--943fa9c90b.md)
- [Available-Dictionary](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Available-Dictionary)
- [Dictionary-ID](Web-HTTP-Reference-Headers-Dictionary-ID--d3bc116ea4.md)
- [Use-As-Dictionary](Web-HTTP-Reference-Headers-Use-As-Dictionary--5eb7c42b8f.md)
- [RFC 9842: Compression Dictionary Transport](https://www.rfc-editor.org/info/rfc9842/)
- [Resources for Compression Dictionary Transport](https://use-as-dictionary.com/)
