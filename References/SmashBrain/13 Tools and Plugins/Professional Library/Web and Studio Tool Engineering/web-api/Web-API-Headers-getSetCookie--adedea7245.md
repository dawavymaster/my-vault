---
title: 'MDN — Headers: getSetCookie() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Headers/getSetCookie
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c0cf751cb13fc76fd6e98ca491c0ad4b33b646009e3b38a62fd4269bd4b95f66
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 191
---

# MDN — Headers: getSetCookie() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Headers](Web-API-Headers--e883701e06.md) · [HTTP: Hypertext Transfer Protocol](../web-http/Web-HTTP--b32a60486b.md) · [Set-Cookie header](../web-http/Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Headers/getSetCookie) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/headers/getsetcookie/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/headers/getsetcookie/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Headers.getSetCookie`

## Reference text

*[worker availability: see upstream page]*

The **`getSetCookie()`** method of the [Headers](Web-API-Headers--e883701e06.md) interface returns an array containing the values of all [Set-Cookie](../web-http/Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md) headers associated with a response. This allows [Headers](Web-API-Headers--e883701e06.md) objects to handle having multiple `Set-Cookie` headers, which wasn't possible prior to its implementation.

This method is intended for use on server environments (for example Node.js). Browsers block frontend JavaScript code from accessing the [Set-Cookie](../web-http/Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md) header, as required by the Fetch spec, which defines `Set-Cookie` as a [forbidden response-header name](https://fetch.spec.whatwg.org/#forbidden-response-header-name) that [must be filtered out](https://fetch.spec.whatwg.org/#ref-for-forbidden-response-header-name%E2%91%A0) from any response exposed to frontend code.

## Syntax

```js-nolint
getSetCookie()
```

### Parameters

None.

### Return value

An array of strings representing the values of all the different `Set-Cookie` headers associated with a response.

If no `Set-Cookie` headers are set, the method will return an empty array (`[ ]`).

## Examples

As alluded to above, running code like the following on the client won't return any results — `Set-Cookie` is filtered out from [Headers](Web-API-Headers--e883701e06.md) retrieved over the network.

```js
fetch("https://example.com").then((response) => {
  console.log(response.headers.getSetCookie());
  // No header values returned
});
```

However, the following could be used to query multiple `Set-Cookie` values. This is much more useful on the server, but it would also work on the client.

```js
const headers = new Headers({
  "Set-Cookie": "name1=value1",
});

headers.append("Set-Cookie", "name2=value2");

headers.getSetCookie();
// Returns ["name1=value1", "name2=value2"]
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Headers/getSetCookie)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Headers/getSetCookie)

## See also

- [HTTP](../web-http/Web-HTTP--b32a60486b.md)
- [Set-Cookie](../web-http/Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md)
