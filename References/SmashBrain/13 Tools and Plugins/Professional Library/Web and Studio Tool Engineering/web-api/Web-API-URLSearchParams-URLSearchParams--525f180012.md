---
title: 'MDN — URLSearchParams: URLSearchParams() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/URLSearchParams/URLSearchParams
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 608ff8f37ac0d139778e6a23dde77e9aea1a03bb6668219df625f34a2c38c3ea
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 169
---

# MDN — URLSearchParams: URLSearchParams() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Percent-encoding](../glossary/Glossary-Percent-encoding--d7022a533d.md) · [File](Web-API-File--8e419181af.md) · [FormData](Web-API-FormData--8065b9d797.md) · [URLSearchParams](Web-API-URLSearchParams--796a7aa970.md) · [Iterators and generators](../web-javascript/Web-JavaScript-Guide-Iterators_and_generators--56cc39fac0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/URLSearchParams/URLSearchParams) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/urlsearchparams/urlsearchparams/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/urlsearchparams/urlsearchparams/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.URLSearchParams.URLSearchParams`

## Reference text

*[worker availability: see upstream page]*

The **`URLSearchParams()`** constructor creates and returns a
new [URLSearchParams](Web-API-URLSearchParams--796a7aa970.md) object.

## Syntax

```js-nolint
new URLSearchParams()
new URLSearchParams(options)
```

### Parameters

- `options` *[optional]*
  - : One of:
    - A string, which will be parsed from `application/x-www-form-urlencoded` format. A leading `'?'` character is ignored. This is the only form that decodes [percent-encoding](../glossary/Glossary-Percent-encoding--d7022a533d.md), and decodes `+` to U+0020 SPACE.
    - A literal sequence of name-value string pairs, or any object — such as a [FormData](Web-API-FormData--8065b9d797.md) object — with an [iterator](../web-javascript/Web-JavaScript-Guide-Iterators_and_generators--56cc39fac0.md) that produces a sequence of string pairs. Note that [File](Web-API-File--8e419181af.md) entries will be serialized as `[object File]` rather than as their filename (as they would in an `application/x-www-form-urlencoded` form).
    - A record of string keys and string values. Note that nesting is not supported.

### Return value

A [URLSearchParams](Web-API-URLSearchParams--796a7aa970.md) object instance.

## Examples

The following example shows how to create a [URLSearchParams](Web-API-URLSearchParams--796a7aa970.md) object from
various inputs.

```js
// Retrieve params via url.search, passed into constructor
const url = new URL("https://example.com?foo=1&bar=2");
const params1 = new URLSearchParams(url.search);

// Get the URLSearchParams object directly from a URL object
const params1a = url.searchParams;

// Pass in a string literal
const params2 = new URLSearchParams("foo=1&bar=2");
const params2a = new URLSearchParams("?foo=1&bar=2");

// Pass in a sequence of pairs
const params3 = new URLSearchParams([
  ["foo", "1"],
  ["bar", "2"],
]);

// Pass in a record
const params4 = new URLSearchParams({ foo: "1", bar: "2" });
```

This example shows how to build a new URL with an object of search parameters from an existing URL that has search parameters.

```js
const url = new URL("https://example.com/?a=hello&b=world");

console.log(url.href);
// https://example.com/?a=hello&b=world

console.log(url.origin);
// https://example.com

const addParams = {
  c: "a",
  d: 2,
  e: false,
};

const newParams = new URLSearchParams([
  ...Array.from(url.searchParams.entries()), // [["a","hello"],["b","world"]]
  ...Object.entries(addParams), // [["c","a"],["d",2],["e",false]]
]).toString();
console.log(newParams);
// a=hello&b=world&c=a&d=2&e=false

const newURL = new URL(`${url.origin}${url.pathname}?${newParams}`);

console.log(newURL.href);
// https://example.com/?a=hello&b=world&c=a&d=2&e=false

// Here it is as a function that accepts (URL, Record<string, string>)
const addSearchParams = (url, params = {}) =>
  new URL(
    `${url.origin}${url.pathname}?${new URLSearchParams([
      ...Array.from(url.searchParams.entries()),
      ...Object.entries(params),
    ])}`,
  );
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/URLSearchParams/URLSearchParams)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/URLSearchParams/URLSearchParams)
