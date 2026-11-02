---
title: 'MDN — CookieStore: set() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CookieStore/set
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 47edf0f8b0ae24a0d27e53f58db8ddd4365ce8f298211a1c1952e065e0f1be94
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 520
---

# MDN — CookieStore: set() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CookieStore](Web-API-CookieStore--82757145a6.md) · [CookieStore: get() method](Web-API-CookieStore-get--a68e120f36.md) · [CookieStore: getAll() method](Web-API-CookieStore-getAll--aabdd60e47.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Set-Cookie header](../web-http/Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CookieStore/set) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cookiestore/set/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cookiestore/set/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.CookieStore.set`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`set()`** method of the [CookieStore](Web-API-CookieStore--82757145a6.md) interface sets a cookie with the given `name` and `value` or `options` object.

## Syntax

```js-nolint
set(name, value)
set(options)
```

### Parameters

This method requires one of the following:

- `name` *[optional]*
  - : A string with the name of the cookie.
- `value` *[optional]*
  - : A string with the value of the cookie.

Or

- `options` *[optional]*
  - : An object containing:
    - `domain` *[optional]*
      - : A string containing the domain of the cookie. Defaults to `null`.
    - `expires` *[optional]*
      - : A timestamp, given as [Unix time](https://developer.mozilla.org/en-US/docs/Glossary/Unix%20time) in milliseconds, containing the expiration date of the cookie. Defaults to `null`.
    - `maxAge` *[optional]*
      - : A number representing the number of seconds until the cookie expires. A zero or negative number will expire the cookie immediately. If both `expires` and `maxAge` are set, the `set()` call fails with a `TypeError`. Defaults to `null`.
    - `name`
      - : A string with the name of a cookie.
    - `partitioned` *[optional]*
      - : A boolean value that defaults to `false`. If set to `true`, the set cookie will be a partitioned cookie. See [Cookies Having Independent Partitioned State (CHIPS)](../web-privacy/Web-Privacy-Guides-Third-party_cookies-Partitioned_cookies--e54de5d7ca.md) for more information.
    - `path` *[optional]*
      - : A string containing the path of the cookie. Defaults to `/`.
    - `sameSite` *[optional]*
      - : One of the following [`SameSite`](../web-http/Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md) values: [`"strict"`](../web-http/Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md), [`"lax"`](../web-http/Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md), or [`"none"`](../web-http/Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md).
    - `value`
      - : A string with the value of the cookie.

> [!NOTE]
> While the values can be set here and will be used internally, some browsers will only return `name` and `value` options from [CookieStore.get()](Web-API-CookieStore-get--a68e120f36.md) and [CookieStore.getAll()](Web-API-CookieStore-getAll--aabdd60e47.md).

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) when setting the cookie completes.

### Exceptions

- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the origin cannot be [serialized](https://developer.mozilla.org/en-US/docs/Glossary/Serialization) to a URL.
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if:
    - Both the `expires` and `maxAge` properties are set.
    - Setting the cookie with the given `name` and `value` or `options` fails in any other way.

## Examples

<!-- The examples don't work as live examples in MDN environment (due to unknown errors) -->

### Setting a cookie with name and value

This example sets a cookie by passing a `name` and `value` of "cookie1" and "cookie1-value", respectively.
The other properties of the cookie are set with default values, as defined in the [`options`](#options) parameter.

The code first waits for the cookie to be set: as this operation can fail, the operation is performed in a `try...catch` block and any errors are logged to the console.
It then gets and logs the cookie that was just set.

```js
async function cookieTest() {
  // Set cookie: passing name and value
  try {
    await cookieStore.set("cookie1", "cookie1-value");
  } catch (error) {
    console.log(`Error setting cookie1: ${error}`);
  }

  // Get the cookie and log its values
  const cookie = await cookieStore.get("cookie1");
  console.log(cookie);
}
```

### Setting a cookie with options

This example sets a cookie by passing an `options` object with `name`, `value`, `expires`, and `partitioned`.

The code first waits for the cookie to be set: as this operation can fail, the operation is performed in a `try...catch` block and any errors are logged to the console.
It then gets and logs the cookie that was just set.

```js
async function cookieTest() {
  const day = 24 * 60 * 60 * 1000;
  const cookieName = "cookie2";
  try {
    // Set cookie: passing options
    await cookieStore.set({
      name: cookieName,
      value: `${cookieName}-value`,
      expires: Date.now() + day,
      partitioned: true,
    });
  } catch (error) {
    log(`Error setting ${cookieName}: ${error}`);
    console.log(error);
  }

  // Log the new cookie
  const cookie = await cookieStore.get(cookieName);
  console.log(cookie);
}
```

### Setting cookies with the same name

These calls create two separate cookies because their paths differ:

```js
await cookieStore.set({ name: "theme", value: "light", path: "/" });
await cookieStore.set({ name: "theme", value: "dark", path: "/docs" });
```

On a page under `/docs/`, [cookieStore.getAll("theme")](Web-API-CookieStore-getAll--aabdd60e47.md) can retrieve both cookies. Calling `cookieStore.set("theme", "blue")` updates the cookie at the default path `/`, leaving the `/docs` cookie unchanged.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CookieStore/set)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CookieStore/set)
