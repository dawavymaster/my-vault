---
title: 'MDN — data: URLs'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/URI/Reference/Schemes/data
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3ee7cf16494f60ce9ae990e7a8ccad8229808abd327388a3ba557e2294c286ba
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 819
---

# MDN — data: URLs

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Base64](../glossary/Glossary-Base64--04edb03913.md) · [Percent-encoding](../glossary/Glossary-Percent-encoding--d7022a533d.md) · [WorkerGlobalScope: btoa() method](../web-api/Web-API-WorkerGlobalScope-btoa--a9fbc99c2e.md) · [`<url>` CSS type](../web-css/Web-CSS-Reference-Values-url_value--400b4d5840.md) · [Media types (MIME types)](../web-http/Web-HTTP-Guides-MIME_types--58888ec1a1.md) · [Common media types](../web-http/Web-HTTP-Guides-MIME_types-Common_types--b7bec2afb7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/URI/Reference/Schemes/data) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/uri/reference/schemes/data/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/uri/reference/schemes/data/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `uri-scheme`
- browser-compat: `http.data-url`

## Reference text

**Data URLs**, URLs prefixed with the `data:` scheme, allow content creators to embed small files inline in documents. They were formerly known as "data URIs" until that name was retired by the WHATWG.

> [!NOTE]
> Data URLs are treated as unique opaque origins by modern browsers, rather than inheriting the origin of the settings object responsible for the navigation.

## Syntax

```url
data:[<media-type>][;base64],<data>
```

- `data:`
  - : The scheme of the URL.
- `<media-type>` *[optional]*
  - : The [MIME type](../web-http/Web-HTTP-Guides-MIME_types--58888ec1a1.md) indicating the type of data, such as `image/jpeg` for a JPEG image file. If omitted, defaults to `text/plain;charset=US-ASCII`. You can find [a full dissection of MIME type structure](../web-http/Web-HTTP-Guides-MIME_types--58888ec1a1.md) and [a table of common MIME types on the web](../web-http/Web-HTTP-Guides-MIME_types-Common_types--b7bec2afb7.md).
- `;base64` *[optional]*
  - : Indicates that the data should be base64-decoded; see [encoding data into base64 format](#encoding_data_into_base64_format).
- `<data>`
  - : The data itself. If the data contains [characters defined in RFC 3986 as reserved characters](https://datatracker.ietf.org/doc/html/rfc3986#section-2.2), or contains space characters, newline characters, or other non-printing characters, those characters must be [percent-encoded](../glossary/Glossary-Percent-encoding--d7022a533d.md). If the data is textual, you can embed the text (using the appropriate entities or escapes based on the enclosing document's type). Otherwise, you can specify `base64` to embed base64-encoded binary data.

A few examples:

- `data:,Hello%2C%20World%21`
  - : The text/plain data `Hello, World!`. Note how the comma is [percent-encoded](../glossary/Glossary-Percent-encoding--d7022a533d.md) as `%2C`, and the space character as `%20`.
- `data:text/plain,Hello%2C%20%57%6F%72%6C%64%21`
  - : The text/plain data `Hello, World!`, with the `World` characters percent-encoded as well as the comma and space characters: you can percent-encode any characters, if they don't need to be encoded. Note that [decodeURIComponent()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/decodeURIComponent) can be used to decode all encoded characters.
- `data:text/plain;base64,SGVsbG8sIFdvcmxkIQ==`
  - : base64-encoded version of the above
- `data:text/html,%3Ch1%3EHello%2C%20World%21%3C%2Fh1%3E`
  - : An HTML document with `<h1>Hello, World!</h1>`
- `data:text/html,%3Cscript%3Ealert%28%27hi%27%29%3B%3C%2Fscript%3E`
  - : An HTML document with `<script>alert('hi');</script>` that executes a JavaScript alert. Note that the closing script tag is required.

## Encoding data into base64 format

Base64 is a group of binary-to-text encoding schemes that represent binary data in an [ASCII](https://developer.mozilla.org/en-US/docs/Glossary/ASCII) string format by translating it into a radix-64 representation. By consisting only of characters permitted by the URL syntax ("URL safe"), we can safely encode binary data in data URLs. Base64 uses the characters `+` and `/`, which may have special meanings in URLs. Because Data URLs have no URL path segments or query parameters, this encoding is safe in this context.

### Encoding in JavaScript

The Web APIs have native methods to encode or decode to base64: [Base64](../glossary/Glossary-Base64--04edb03913.md).

### Encoding on a Unix system

Base64 encoding of a file or string on Linux and macOS systems can be achieved using the command-line `base64` (or, as an alternative, the `uuencode` utility with `-m` argument).

```bash
echo -n hello|base64
# outputs to console: aGVsbG8=

echo -n hello>a.txt
base64 a.txt
# outputs to console: aGVsbG8=

base64 a.txt>b.txt
# outputs to file b.txt: aGVsbG8=
```

### Encoding on Microsoft Windows

On Windows, [Convert.ToBase64String](https://learn.microsoft.com/en-us/dotnet/api/system.convert.tobase64string?view=net-5.0) from PowerShell can be used to perform the Base64 encoding:

```plain
[convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("hello"))
# outputs to console: aGVsbG8=
```

Alternatively, a GNU/Linux shell (such as [WSL](https://en.wikipedia.org/wiki/Windows_Subsystem_for_Linux)) provides the utility `base64`:

```bash
bash$ echo -n hello | base64
# outputs to console: aGVsbG8=
```

## Common problems

This section describes problems that commonly occur when creating and using `data` URLs.

```plain
data:text/html,lots of text…<p><span class%3D"bottom">bottom</span>?arg=val</p>
```

This represents an HTML resource whose contents are:

```html
lots of text…
<p><span class="bottom">bottom</span>?arg=val</p>
```

- Syntax
  - : The format for `data` URLs is very simple, but it's easy to forget to put a comma before the "data" segment, or to incorrectly encode the data into base64 format.
- Formatting in HTML
  - : A `data` URL provides a file within a file, which can potentially be very wide relative to the width of the enclosing document. As a URL, the `data` should be formattable with whitespace (linefeed, tab, or spaces), but there are practical issues that arise [when using base64 encoding](https://bugzil.la/73026#c12).
- Length limitations
  - : Browsers are not required to support any particular maximum length of data.
    Chromium and Firefox limit `data` URLs to 512MB, and Safari (WebKit) limits them to 2048MB.
    Note that Firefox 97 increased the limit from 256KB to 32MB, and [Firefox 136 increased it to 512MB](https://developer.mozilla.org/en-US/docs/Mozilla/Firefox/Releases/136).
- Lack of error handling
  - : Invalid parameters in media, or typos when specifying `'base64'`, are ignored, but no error is provided.
- No support for query strings, etc.
  - : The data portion of a data URL is opaque, so an attempt to use a query string (page-specific parameters, with the syntax `<url>?parameter-data`) with a data URL will just include the query string in the data the URL represents.
- Security issues
  - : A number of security issues (for example, phishing) have been associated with data URLs, and navigating to them in the browser's top level. To mitigate such issues, top-level navigation to `data:` URLs is blocked in all modern browsers. See [this blog post from the Mozilla Security Team](https://blog.mozilla.org/security/2017/11/27/blocking-top-level-navigations-data-urls-firefox-59/) for more details.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/URI/Reference/Schemes/data)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/URI/Reference/Schemes/data)

## See also

- [Base64](../glossary/Glossary-Base64--04edb03913.md)
- [Percent-encoding](../glossary/Glossary-Percent-encoding--d7022a533d.md)
- [atob()](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/atob)
- [btoa()](../web-api/Web-API-WorkerGlobalScope-btoa--a9fbc99c2e.md)
- CSS [&lt;url&gt;](../web-css/Web-CSS-Reference-Values-url_value--400b4d5840.md)
- [URI](https://developer.mozilla.org/en-US/docs/Glossary/URI)
