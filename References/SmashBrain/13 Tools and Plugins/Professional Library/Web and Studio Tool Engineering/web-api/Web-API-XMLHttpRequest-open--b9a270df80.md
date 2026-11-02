---
title: 'MDN — XMLHttpRequest: open() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/open
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5608ce6f58b65b8cbf2dff45350cb7135ea577884b81cfd2726f561a9cbe18e3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 242
---

# MDN — XMLHttpRequest: open() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [URL](Web-API-URL--0c7990c7b3.md) · [Worker](Web-API-Worker--631c914a06.md) · [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md) · [XMLHttpRequest: send() method](Web-API-XMLHttpRequest-send--52f4080449.md) · [XMLHttpRequest: setRequestHeader() method](Web-API-XMLHttpRequest-setRequestHeader--ce32961a15.md) · [Using XMLHttpRequest](Web-API-XMLHttpRequest_API-Using_XMLHttpRequest--69c00fe26a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/open) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xmlhttprequest/open/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xmlhttprequest/open/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.XMLHttpRequest.open`

## Reference text

*[worker availability: see upstream page]*

The [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md) method **`open()`**
initializes a newly-created request, or re-initializes an existing one.

> [!NOTE]
> Calling this method for an already active request
> (one for which `open()` has already been called) is the equivalent of calling
> [abort()](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/abort).

## Syntax

```js-nolint
open(method, url)
open(method, url, async)
open(method, url, async, user)
open(method, url, async, user, password)
```

### Parameters

- `method`
  - : The [HTTP request method](../web-http/Web-HTTP-Reference-Methods--8deb07e25e.md) to use, such as
    `"GET"`, `"POST"`, `"PUT"`, `"DELETE"`,
    etc. Ignored for non-HTTP(S) URLs.
- `url`
  - : A string or any other object with a [stringifier](https://developer.mozilla.org/en-US/docs/Glossary/stringifier) — including a [URL](Web-API-URL--0c7990c7b3.md) object — that provides the URL of the resource to send the request to.
- `async` *[optional]*
  - : An optional Boolean parameter, defaulting to `true`, indicating whether
    or not to perform the operation asynchronously. If this value is `false`,
    the `send()` method does not return until the response is received. If
    `true`, notification of a completed transaction is provided using event
    listeners. This _must_ be true if the `multipart` attribute is
    `true`, or an exception will be thrown.

    > [!NOTE]
    > Synchronous requests on the main thread can
    > be easily disruptive to the user experience and should be avoided; in fact, many
    > browsers have deprecated synchronous XHR support on the main thread entirely.
    > Synchronous requests are permitted in [Worker](Web-API-Worker--631c914a06.md)s.

- `user` *[optional]*
  - : The optional user name to use for authentication purposes; by default, this is the
    `null` value.
- `password` *[optional]*
  - : The optional password to use for authentication purposes; by default, this is the
    `null` value.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/open)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/open)

## See also

- [Using XMLHttpRequest](Web-API-XMLHttpRequest_API-Using_XMLHttpRequest--69c00fe26a.md)
- Related [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md) methods:
  [setRequestHeader()](Web-API-XMLHttpRequest-setRequestHeader--ce32961a15.md),
  [send()](Web-API-XMLHttpRequest-send--52f4080449.md), and
  [abort()](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/abort)
