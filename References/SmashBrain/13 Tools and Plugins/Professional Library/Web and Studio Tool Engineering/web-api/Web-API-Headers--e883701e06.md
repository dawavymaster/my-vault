---
title: MDN — Headers
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Headers
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bfe9400e220b6053b43a7259cd85460a281c4830450ce7e43a1f0dbe98eb8892
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 673
---

# MDN — Headers

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md) · [Headers: Headers() constructor](Web-API-Headers-Headers--120a4830d2.md) · [Headers: append() method](Web-API-Headers-append--fb9724ae87.md) · [Headers: forEach() method](Web-API-Headers-forEach--fd0fd4824a.md) · [Headers: get() method](Web-API-Headers-get--0fd87e3241.md) · [Headers: getSetCookie() method](Web-API-Headers-getSetCookie--adedea7245.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Headers) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/headers/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/headers/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.Headers`

## Reference text

*[worker availability: see upstream page]*

The **`Headers`** interface of the [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md) allows you to perform various actions on [HTTP request and response headers](../web-http/Web-HTTP-Reference-Headers--37f11ec82c.md). These actions include retrieving, setting, adding to, and removing headers from the list of the request's headers.

You can retrieve a `Headers` object via the [Request.headers](https://developer.mozilla.org/en-US/docs/Web/API/Request/headers) and [Response.headers](https://developer.mozilla.org/en-US/docs/Web/API/Response/headers) properties, and create a new `Headers` object using the [Headers()](Web-API-Headers-Headers--120a4830d2.md) constructor. Compared to using plain objects, using `Headers` objects to send requests provides some additional input sanitization. For example, it normalizes header names to lowercase, strips leading and trailing whitespace from header values, and prevents certain headers from being set.

> [!NOTE]
> You can find out more about the available headers by reading our [HTTP headers](../web-http/Web-HTTP-Reference-Headers--37f11ec82c.md) reference.

## Description

A `Headers` object has an associated header list, which is initially empty and consists of zero or more name and value pairs. You can add to this using methods like [append()](Web-API-Headers-append--fb9724ae87.md) (see [Examples](#examples).) In all methods of this interface, header names are matched by case-insensitive byte sequence.

An object implementing `Headers` can directly be used in a [for...of](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/for///of) structure, instead of [entries()](https://developer.mozilla.org/en-US/docs/Web/API/Headers/entries): `for (const p of myHeaders)` is equivalent to `for (const p of myHeaders.entries())`.

### Modification restrictions

Some `Headers` objects have restrictions on whether the [set()](Web-API-Headers-set--367e4fc4b0.md), [delete()](https://developer.mozilla.org/en-US/docs/Web/API/Headers/delete), and [append()](Web-API-Headers-append--fb9724ae87.md) methods can mutate the header. The modification restrictions are set depending on how the `Headers` object is created.

- For headers created with [Headers()](Web-API-Headers-Headers--120a4830d2.md) constructor, there are no modification restrictions.
- For headers of [Request](Web-API-Request--770242b0f7.md) objects:
  - If the request's [mode](Web-API-Request-mode--ccf8750b05.md) is `no-cors`, you can modify any [CORS-safelisted request header](https://developer.mozilla.org/en-US/docs/Glossary/CORS-safelisted%20request%20header) name/value.
  - Otherwise, you can modify any [non-forbidden request header](https://developer.mozilla.org/en-US/docs/Glossary/forbidden%20request%20header) name/value.
- For headers of [Response](Web-API-Response--3be930f95e.md) objects:
  - If the response is created using [Response.error()](Web-API-Response-error_static--87e4c46c33.md) or [Response.redirect()](https://developer.mozilla.org/en-US/docs/Web/API/Response/redirect_static), or received from a [fetch()](Web-API-Window-fetch--920006feb5.md) call, the headers are immutable and cannot be modified.
  - Otherwise, if the response is created using [Response()](Web-API-Response-Response--9d25c8b52d.md) or [Response.json()](Web-API-Response-json_static--cf658bf803.md), you can modify any [non-forbidden response header](https://developer.mozilla.org/en-US/docs/Glossary/forbidden%20response%20header%20name) name/value.

All of the Headers methods will throw a [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) if you try to pass in a reference to a name that isn't a [valid HTTP Header name](https://fetch.spec.whatwg.org/#concept-header-name). The mutation operations will throw a `TypeError` if the header is immutable. In any other failure case they fail silently.

## Constructor

- [Headers()](Web-API-Headers-Headers--120a4830d2.md)
  - : Creates a new `Headers` object.

## Instance methods

- [Headers.append()](Web-API-Headers-append--fb9724ae87.md)
  - : Appends a new value onto an existing header inside a `Headers` object, or adds the header if it does not already exist.
- [Headers.delete()](https://developer.mozilla.org/en-US/docs/Web/API/Headers/delete)
  - : Deletes a header from a `Headers` object.
- [Headers.entries()](https://developer.mozilla.org/en-US/docs/Web/API/Headers/entries)
  - : Returns an [iterator](../web-javascript/Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) allowing you to go through all key/value pairs contained in this object.
- [Headers.forEach()](Web-API-Headers-forEach--fd0fd4824a.md)
  - : Executes a provided function once for each key/value pair in this `Headers` object.
- [Headers.get()](Web-API-Headers-get--0fd87e3241.md)
  - : Returns a [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) sequence of all the values of a header within a `Headers` object with a given name.
- [Headers.getSetCookie()](Web-API-Headers-getSetCookie--adedea7245.md)
  - : Returns an array containing the values of all [Set-Cookie](../web-http/Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md) headers associated with a response.
- [Headers.has()](https://developer.mozilla.org/en-US/docs/Web/API/Headers/has)
  - : Returns a boolean stating whether a `Headers` object contains a certain header.
- [Headers.keys()](https://developer.mozilla.org/en-US/docs/Web/API/Headers/keys)
  - : Returns an [iterator](../web-javascript/Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) allowing you to go through all keys of the key/value pairs contained in this object.
- [Headers.set()](Web-API-Headers-set--367e4fc4b0.md)
  - : Sets a new value for an existing header inside a `Headers` object, or adds the header if it does not already exist.
- [Headers.values()](https://developer.mozilla.org/en-US/docs/Web/API/Headers/values)
  - : Returns an [iterator](../web-javascript/Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) allowing you to go through all values of the key/value pairs contained in this object.

> [!NOTE]
> To be clear, the difference between [Headers.set()](Web-API-Headers-set--367e4fc4b0.md) and [Headers.append()](Web-API-Headers-append--fb9724ae87.md) is that if the specified header does already exist and does accept multiple values, [Headers.set()](Web-API-Headers-set--367e4fc4b0.md) will overwrite the existing value with the new one, whereas [Headers.append()](Web-API-Headers-append--fb9724ae87.md) will append the new value onto the end of the set of values. See their dedicated pages for example code.

> [!NOTE]
> When Header values are iterated over, they are automatically sorted in lexicographical order, and values from duplicate header names are combined.

## Examples

In the following snippet, we create a new header using the `Headers()` constructor, add a new header to it using `append()`, then return that header value using `get()`:

```js
const myHeaders = new Headers();

myHeaders.append("Content-Type", "text/xml");
myHeaders.get("Content-Type"); // should return 'text/xml'
```

The same can be achieved by passing an array of arrays or an object literal to the constructor:

```js
let myHeaders = new Headers({
  "Content-Type": "text/xml",
});

// or, using an array of arrays:
myHeaders = new Headers([["Content-Type", "text/xml"]]);

myHeaders.get("Content-Type"); // should return 'text/xml'
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Headers)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Headers)

## See also

- [ServiceWorker API](Web-API-Service_Worker_API--dd1581f80f.md)
- [HTTP access control (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md)
- [HTTP](../web-http/Web-HTTP--b32a60486b.md)
