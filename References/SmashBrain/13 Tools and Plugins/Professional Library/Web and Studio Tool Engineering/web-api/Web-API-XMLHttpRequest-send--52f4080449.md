---
title: 'MDN — XMLHttpRequest: send() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/send
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 70424538262b770af3ee2f6ef0f2171cd37b9e5b8d01bf659262771bcf418c8d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 262
---

# MDN — XMLHttpRequest: send() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Document](Web-API-Document--50ea3a2869.md) · [FormData](Web-API-FormData--8065b9d797.md) · [URLSearchParams](Web-API-URLSearchParams--796a7aa970.md) · [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/send) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xmlhttprequest/send/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xmlhttprequest/send/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.XMLHttpRequest.send`

## Reference text

*[worker availability: see upstream page]*

The [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md) method
**`send()`** sends the request to the server.

If the
request is asynchronous (which is the default), this method returns as soon as the
request is sent and the result is delivered using events. If the request is synchronous,
this method doesn't return until the response has arrived.

`send()` accepts an optional parameter which lets you specify the request's
body; this is primarily used for requests such as [PUT](../web-http/Web-HTTP-Reference-Methods-PUT--e2f7affe00.md). If the request
method is [GET](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) or [HEAD](../web-http/Web-HTTP-Reference-Methods-HEAD--3f1e6df4e6.md), the `body`
parameter is ignored and the request body is set to `null`.

If no [Accept](../web-http/Web-HTTP-Reference-Headers-Accept--9b35a58863.md) header has been set using the
[setRequestHeader()](Web-API-XMLHttpRequest-setRequestHeader--ce32961a15.md), an
`Accept` header with the type `"*/*"` (any type) is sent.

## Syntax

```js-nolint
send()
send(body)
```

### Parameters

- `body` *[optional]*
  - : A body of data to be sent in the XHR request. This can be:
    - A [Document](Web-API-Document--50ea3a2869.md), in which case it is serialized before being sent.
    - An `XMLHttpRequestBodyInit`, which [per the Fetch spec](https://fetch.spec.whatwg.org/#typedefdef-xmlhttprequestbodyinit) can be a [Blob](Web-API-Blob--ebae84163e.md), an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), a [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md), a [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md), a [FormData](Web-API-FormData--8065b9d797.md), a [URLSearchParams](Web-API-URLSearchParams--796a7aa970.md), or a string.
    - `null`

    If no value is specified for the body, a default value of `null` is used.

The best way to send binary content (e.g., in file uploads) is by using
a [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md), a [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) or a [Blob](Web-API-Blob--ebae84163e.md) object
in conjunction with the `send()` method.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if `send()` has already been invoked for the request, and/or the request is complete.
- `NetworkError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the resource type to be fetched is a Blob, and the method is not `GET`.

## Example: GET

```js
const xhr = new XMLHttpRequest();
xhr.open("GET", "/server", true);

xhr.onload = () => {
  // Request finished. Do processing here.
};

xhr.send(null);
// xhr.send('string');
// xhr.send(new Blob());
// xhr.send(new Int8Array());
// xhr.send(document);
```

## Example: POST

```js
const xhr = new XMLHttpRequest();
xhr.open("POST", "/server", true);

// Send the proper header information along with the request
xhr.setRequestHeader("Content-Type", "application/x-www-form-urlencoded");

xhr.onreadystatechange = () => {
  // Call a function when the state changes.
  if (xhr.readyState === XMLHttpRequest.DONE && xhr.status === 200) {
    // Request finished. Do processing here.
  }
};
xhr.send("foo=bar&lorem=ipsum");
// xhr.send(new Int8Array());
// xhr.send(document);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/send)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/send)

## See also

- [Using XMLHttpRequest](Web-API-XMLHttpRequest_API-Using_XMLHttpRequest--69c00fe26a.md)
- [HTML in XMLHttpRequest](Web-API-XMLHttpRequest_API-HTML_in_XMLHttpRequest--be25712f72.md)
