---
title: 'MDN — CookieStore: get() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CookieStore/get
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5ea27cabbf1c62c268d4c0a0cfbed0eb708a7abf3b12cc883dddca7284840e96
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 491
---

# MDN — CookieStore: get() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CookieStore](Web-API-CookieStore--82757145a6.md) · [CookieStore: set() method](Web-API-CookieStore-set--d83fbae8d5.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Set-Cookie header](../web-http/Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CookieStore/get) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cookiestore/get/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cookiestore/get/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.CookieStore.get`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`get()`** method of the [CookieStore](Web-API-CookieStore--82757145a6.md) interface returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to a single cookie matching the given `name` or `options` object. The method will return the first cookie that matches.

## Syntax

```js-nolint
get(name)
get(options)
```

### Parameters

This method requires one of the following:

- `name` *[optional]*
  - : A string with the name of a cookie.

Or

- `options` *[optional]*
  - : An object containing:
    - `name`
      - : A string with the name of a cookie.
    - `url`
      - : A string with the URL of a cookie.

> [!NOTE]
> The `url` option enables the modification of a cookie scoped under a particular URL. Service workers can obtain cookies that would be sent to any URL under their scope. From a document you may only obtain the cookies at the current URL, so the only valid URL in a document context is the document's URL.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with an object representing the first cookie matching the submitted `name` or `options`, or `null` if there is no matching cookie.

The object returned for a match contains the following properties:

- `name`
  - : A string containing the name of the cookie.
- `value`
  - : A string containing the value of the cookie.

The following properties are non-standard and should not be relied on:

- `domain` *[experimental]* [Upstream template: non-standard_inline]
  - : A string containing the domain of the cookie.
- `expires` *[experimental]* [Upstream template: non-standard_inline]
  - : A timestamp, given as [Unix time](https://developer.mozilla.org/en-US/docs/Glossary/Unix%20time) in milliseconds, containing the expiration date of the cookie.
- `partitioned` *[experimental]* [Upstream template: non-standard_inline]
  - : A boolean indicating whether the cookie is a partitioned cookie (`true`) or not (`false`). See [Cookies Having Independent Partitioned State (CHIPS)](../web-privacy/Web-Privacy-Guides-Third-party_cookies-Partitioned_cookies--e54de5d7ca.md) for more information.
- `path` *[experimental]* [Upstream template: non-standard_inline]
  - : A string containing the path of the cookie.
- `sameSite` *[experimental]* [Upstream template: non-standard_inline]
  - : One of the following [`SameSite`](../web-http/Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md) values: [`"strict"`](../web-http/Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md), [`"lax"`](../web-http/Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md), or [`"none"`](../web-http/Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md).
- `secure` *[experimental]* [Upstream template: non-standard_inline]
  - : A boolean value indicating whether the cookie is to be used in secure contexts only (`true`) or not (`false`).

### Exceptions

- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the origin does not [serialize](https://developer.mozilla.org/en-US/docs/Glossary/Serialization) to a URL.
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if:
    - The `options` parameter is an empty object.
    - The method is called in the main thread, and the `url` option is specified but does not match the URL of the current window.
    - The method is called in a worker and the `url` option is specified, but does not match the origin of the worker.
    - Querying cookies represented by the given `name` or `options` fails.

## Examples

<!-- The examples don't work as live examples in MDN environment (due to unknown errors) -->

### Getting a cookie by name

This example shows how to get a particular cookie by name.

The code first creates a cookie named "cookie1" using [CookieStore.set()](Web-API-CookieStore-set--d83fbae8d5.md), logging any errors to the console.
It then waits on `get()` to retrieve information about that same cookie.
If the returned promise resolves with an object we log the cookie: otherwise we log that no matching cookie was found.

```js
async function cookieTest() {
  // Set test cookie
  try {
    await cookieStore.set("cookie1", "cookie1-value");
  } catch (error) {
    console.log(`Error setting cookie1: ${error}`);
  }

  // Get cookie, specifying name
  const cookie = await cookieStore.get("cookie1");

  if (cookie) {
    console.log(cookie);
  } else {
    console.log("cookie1: Cookie not found");
  }
}

cookieTest();
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CookieStore/get)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CookieStore/get)
