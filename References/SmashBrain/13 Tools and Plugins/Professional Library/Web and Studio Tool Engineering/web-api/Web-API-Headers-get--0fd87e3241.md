---
title: 'MDN — Headers: get() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Headers/get
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 329c4c7c53c5d9c3eaae92cea24558abe261ce5acb591ea77b735148a6fc0269
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 197
---

# MDN — Headers: get() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Forbidden request header](../glossary/Glossary-Forbidden_request_header--cdc8dec4b4.md) · [Headers](Web-API-Headers--e883701e06.md) · [Headers: append() method](Web-API-Headers-append--fb9724ae87.md) · [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md) · [HTTP: Hypertext Transfer Protocol](../web-http/Web-HTTP--b32a60486b.md) · [Cross-Origin Resource Sharing (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Headers/get) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/headers/get/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/headers/get/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Headers.get`

## Reference text

*[worker availability: see upstream page]*

The **`get()`** method of the [Headers](Web-API-Headers--e883701e06.md) interface
returns a byte string of all the values of a header within a `Headers` object
with a given name. If the requested header doesn't exist in the `Headers`
object, it returns `null`.

For security reasons, some headers can only be controlled by the user agent. These
headers include the [forbidden request headers](../glossary/Glossary-Forbidden_request_header--cdc8dec4b4.md)
and [forbidden response header names](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden_response_header_name).

## Syntax

```js-nolint
get(name)
```

### Parameters

- `name`
  - : The name of the HTTP header whose values you want to retrieve from the
    `Headers` object. If the given name doesn't match the
    [field-name](https://httpwg.org/specs/rfc9110.html#fields.names)
    production in the HTTP specification, this method throws a [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md).
    The name is case-insensitive.

### Return value

A [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) sequence representing the values of the retrieved header or
`null` if this header is not set.

## Examples

Creating an empty `Headers` object is simple:

```js
const myHeaders = new Headers(); // Currently empty
myHeaders.get("Not-Set"); // Returns null
```

You could add a header to this using [Headers.append](Web-API-Headers-append--fb9724ae87.md), then retrieve it
using `get()`:

```js
myHeaders.append("Content-Type", "image/jpeg");
myHeaders.get("Content-Type"); // Returns "image/jpeg"
```

If the header has multiple values associated with it, the byte string will contain all
the values, in the order they were added to the Headers object:

```js
myHeaders.append("Accept-Encoding", "deflate");
myHeaders.append("Accept-Encoding", "gzip");
myHeaders.get("Accept-Encoding"); // Returns "deflate, gzip"
myHeaders
  .get("Accept-Encoding")
  .split(",")
  .map((v) => v.trimStart()); // Returns [ "deflate", "gzip" ]
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Headers/get)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Headers/get)

## See also

- [ServiceWorker API](Web-API-Service_Worker_API--dd1581f80f.md)
- [HTTP access control (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md)
- [HTTP](../web-http/Web-HTTP--b32a60486b.md)
